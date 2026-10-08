"""The blocking LAB GATE (wos_sim/lab_gate.py, `py -m wos_sim.backtest`), Martin's decision of 2026-10-02.

Replaces test_golden_anchors.py, which asserted the retired winner lock on the 13 real army battles.  What is pinned here:

  * the REPRODUCED definition on hand-made rows (interval edge cases, whole-unit survivors, no-call winner);
  * the ratchet: a listed row that stops reproducing FAILS the verdict, a row that starts reproducing prints as
    IMPROVED and is never added silently, --accept-improved only adds;
  * the IMPOSSIBLE flag on the real battles, and that the real battles never touch the verdict;
  * the corpus -> profile converter on the cases the gate depends on (hero slots, aliases, NOT EXPRESSIBLE reasons);
  * the real thing: every row in data/lab_baseline.json still reproduces through the production facade.
"""
from __future__ import annotations

import json
from types import SimpleNamespace
from unittest import mock

import pytest

from wos_sim import backtest, eval_reports, lab_gate as lg
from wos_sim.predictor import serialize
from wos_sim.predictor.profiles import SideProfile


# ----------------------------------------------------------------------------------------------- hand-made rows
def _row(winner="attacker", turns=None, rng=None, sa=None, sd=None, res=None, rid="x", folder="f"):
    def cas(s):
        d = {"survivors": s}
        if res is not None:
            d["survivors_resolution"] = res
        return d
    return {"id": rid, "folder": folder,
            "outcome": {"winner": winner, "turns": turns, "turns_range": rng},
            "attacker": {"casualties": cas(sa)}, "defender": {"casualties": cas(sd)}}


def _ans(winner="attacker", turns=10.0, sa=1.0, sd=0.0, p=1.0, path="deterministic_law"):
    return lg.Answer(winner=winner, turns=turns, survivors={"attacker": sa, "defender": sd}, p_win_own=p, path=path)


def _result(rid, status, folder="f", fails=(), answer=None, detail=""):
    return lg.RowResult(id=rid, folder=folder, status=status, fails=list(fails), answer=answer, detail=detail)


# ----------------------------------------------------------------------------------------------- the definition
class TestReproducedDefinition:
    @pytest.mark.parametrize("turns,expected", [(8.9, False), (9.0, True), (10.0, True), (11.0, True), (11.1, False)])
    def test_a_single_recorded_turn_count_is_widened_by_one_turn_each_side(self, turns, expected):
        ok, fails = lg.score_row(_row(turns=10, rng=[10, 10]), _ans(turns=turns))
        assert ok is expected
        assert (fails == []) is expected and (expected or fails == ["turns"])

    @pytest.mark.parametrize("turns,expected", [(262.9, False), (263.0, True), (264.5, True), (267.0, True), (267.1, False)])
    def test_a_recorded_interval_is_widened_by_one_turn_each_side(self, turns, expected):
        assert lg.score_row(_row(rng=[264, 266]), _ans(turns=turns))[0] is expected

    @pytest.mark.parametrize("turns,expected", [(142.0, False), (143.0, True), (145.0, True), (146.0, False)])
    def test_only_turns_recorded_acts_as_a_zero_width_interval(self, turns, expected):
        assert lg.score_row(_row(turns=144), _ans(turns=turns))[0] is expected

    def test_the_interval_wins_over_the_single_value_when_both_are_recorded(self):
        row = _row(turns=100, rng=[98, 102])
        assert lg.score_row(row, _ans(turns=97.0))[0] is True and lg.score_row(row, _ans(turns=103.0))[0] is True
        assert lg.score_row(row, _ans(turns=104.0))[0] is False

    def test_no_recorded_turns_means_turns_are_not_scored(self):
        row = _row(turns=None, rng=None)
        assert lg.turn_interval(row) is None
        assert lg.score_row(row, _ans(turns=4000.0))[0] is True
        assert lg.score_row(row, _ans(turns=None))[0] is True

    def test_no_facade_turns_with_a_recorded_interval_is_a_miss(self):
        ok, fails = lg.score_row(_row(rng=[5, 6]), _ans(turns=None))
        assert not ok and fails == ["turns"]

    def test_the_wrong_winner_is_a_miss(self):
        ok, fails = lg.score_row(_row(winner="defender", sa=1, sd=0), _ans(winner="attacker"))
        assert not ok and "winner" in fails

    def test_a_coin_flip_that_names_nobody_is_not_reproduced(self):
        ok, fails = lg.score_row(_row(), _ans(winner=None, p=0.5))
        assert not ok and fails == ["no winner named (p = 0.50)"]

    @pytest.mark.parametrize("engine,expected", [(83.4, False), (83.5, True), (84.0, True), (84.49, True), (84.5, False)])
    def test_whole_unit_survivors_must_match_exactly_after_rounding(self, engine, expected):
        row = _row(sa=84, sd=0)
        assert lg.score_row(row, _ans(sa=engine))[0] is expected

    def test_a_loser_with_survivors_the_report_does_not_have_is_a_miss(self):
        ok, fails = lg.score_row(_row(sa=1, sd=0), _ans(sa=1.0, sd=0.6))
        assert not ok and fails == ["survivors (defender)"]

    def test_unrecorded_survivors_are_not_scored(self):
        assert lg.score_row(_row(sa=None, sd=None), _ans(sa=123.0, sd=77.0))[0] is True

    @pytest.mark.parametrize("engine,expected", [(74.9, False), (75.0, True), (85.0, True), (85.1, False)])
    def test_survivors_displayed_with_a_rounding_step_are_scored_within_half_a_step(self, engine, expected):
        row = _row(sa=80, sd=0, res=10)
        assert lg.score_row(row, _ans(sa=engine, sd=0.0))[0] is expected

    def test_every_quantity_has_to_match(self):
        row = _row(rng=[10, 12], sa=3, sd=0)
        assert lg.score_row(row, _ans(turns=11.0, sa=3.0))[0] is True
        for bad in (_ans(winner="defender", turns=11.0, sa=3.0), _ans(turns=30.0, sa=3.0), _ans(turns=11.0, sa=5.0)):
            assert lg.score_row(row, bad)[0] is False

    def test_the_definition_is_written_in_the_module(self):
        text = lg.DEFINITION
        assert "ONE whole turn" in text and "EXACTLY" in text and "0.5 names nobody" in text


# ----------------------------------------------------------------------------------------------- what the facade returns
def _fake_forecast(p, win_med=12.0, loss_med=30.0, own_lost=66.4, enemy_lost=100.0, sim_hold=None):
    dist = lambda m: None if m is None else SimpleNamespace(median=m)
    return SimpleNamespace(
        p_win=SimpleNamespace(p=p), rounds={"win": dist(win_med), "loss": dist(loss_med)},
        army_losses={"own": SimpleNamespace(median=own_lost), "enemy": SimpleNamespace(median=enemy_lost)},
        engine_path="pvp_turn_engine", confidence="directional", engine_note="n",
        near_even=False, sim_hold_rate=None if sim_hold is None else SimpleNamespace(p=sim_hold))


class TestAnswerFromForecast:
    def test_p_above_half_names_the_attacker_and_reads_the_win_turns(self):
        a = lg.answer_from_forecast(_fake_forecast(0.7), 250, 200)
        assert a.winner == "attacker" and a.turns == 12.0
        assert a.survivors["attacker"] == pytest.approx(84.0) and a.survivors["defender"] == pytest.approx(0.0)

    def test_p_below_half_names_the_defender_and_reads_the_loss_turns(self):
        a = lg.answer_from_forecast(_fake_forecast(0.3), 250, 200)
        assert a.winner == "defender" and a.turns == 30.0

    def test_p_exactly_half_names_nobody(self):
        a = lg.answer_from_forecast(_fake_forecast(0.5), 250, 200)
        assert a.winner is None and a.turns is None

    def test_a_named_winner_with_no_runs_on_that_side_has_no_turns(self):
        assert lg.answer_from_forecast(_fake_forecast(0.9, win_med=None), 1, 1).turns is None


# ----------------------------------------------------------------------------------------------- the ratchet
class TestRatchet:
    CORPUS = {"a", "b", "c", "d"}

    def test_everything_listed_still_reproduces(self):
        v = lg.ratchet_verdict(["a", "b"], {"a", "b"}, self.CORPUS)
        assert v["ok"] and v["dropped"] == [] and v["improved"] == []

    def test_a_listed_row_that_stops_reproducing_fails_the_verdict(self):
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS)
        assert not v["ok"] and v["dropped"] == ["b"] and v["missing_from_corpus"] == []

    def test_a_new_row_prints_as_improved_and_does_not_fail(self):
        v = lg.ratchet_verdict(["a"], {"a", "c"}, self.CORPUS)
        assert v["ok"] and v["improved"] == ["c"]

    def test_an_improvement_never_pays_for_a_drop(self):
        v = lg.ratchet_verdict(["a", "b"], {"a", "c", "d"}, self.CORPUS)
        assert not v["ok"] and v["dropped"] == ["b"] and v["improved"] == ["c", "d"]

    def test_a_listed_row_that_left_the_corpus_is_a_drop(self):
        v = lg.ratchet_verdict(["a", "gone"], {"a"}, self.CORPUS)
        assert not v["ok"] and v["dropped"] == ["gone"] and v["missing_from_corpus"] == ["gone"]

    # ---- Stage 8R R1: SOURCE / EVIDENCE rows (design v2.1 ratchet rule 1)
    def test_an_evidence_row_that_drops_fails(self):
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS, source_ids={"a"})
        assert not v["ok"] and v["dropped_evidence"] == ["b"] and v["dropped_source"] == []

    def test_a_source_row_that_drops_fails_unless_accepted(self):
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS, source_ids={"b"})
        assert not v["ok"] and v["dropped_source"] == ["b"] and v["blocking"] == ["b"]

    def test_a_source_row_retired_with_a_dated_reason_passes_and_stays_visible(self):
        accepted = lg.accepted_source_drops({"source_drops_accepted": {
            "b": {"date": "2026-10-03", "reason": "cell replaced by the T5b measurement"}}})
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS, source_ids={"b"}, accepted=accepted)
        assert v["ok"] and v["dropped"] == ["b"] and v["dropped_source_accepted"] == ["b"]

    @pytest.mark.parametrize("entry", [{"reason": "no date"}, {"date": "yesterday", "reason": "bad date"},
                                       {"date": "2026-10-03", "reason": "  "}, "just a string"])
    def test_an_acceptance_without_a_date_and_a_reason_does_not_count(self, entry):
        accepted = lg.accepted_source_drops({"source_drops_accepted": {"b": entry}})
        assert accepted == {}
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS, source_ids={"b"}, accepted=accepted)
        assert not v["ok"]

    def test_an_acceptance_never_excuses_an_evidence_row(self):
        accepted = lg.accepted_source_drops({"source_drops_accepted": {
            "b": {"date": "2026-10-03", "reason": "tried to retire an evidence row"}}})
        v = lg.ratchet_verdict(["a", "b"], {"a"}, self.CORPUS, source_ids=set(), accepted=accepted)
        assert not v["ok"] and v["dropped_evidence"] == ["b"] and v["dropped_source_accepted"] == []

    def test_source_and_evidence_counts(self):
        v = lg.ratchet_verdict(["a", "b", "c"], {"a", "b", "c"}, self.CORPUS, source_ids={"a", "z"})
        assert v["ok"] and v["n_source"] == 1 and v["n_evidence"] == 2

    def test_an_untagged_baseline_row_counts_as_evidence(self):
        assert lg.baseline_source_ids({"row_tags": {"a": {"source": True}, "b": {"source": False}}}) == {"a"}
        assert lg.baseline_source_ids({}) == set()


class TestRun:
    """lab_gate.run / --accept-improved on a three-row corpus with the replay stubbed."""

    CORPUS = {"generated_at": "t", "rows": [_row(rid="r1"), _row(rid="r2"), _row(rid="r3")]}

    def _patch(self, monkeypatch, tmp_path, baseline_ids, reproduced):
        path = tmp_path / "lab_baseline.json"
        if baseline_ids is not None:
            path.write_text(json.dumps(lg.baseline_document([], self.CORPUS, 25, 1, baseline_ids)), encoding="utf-8")
        monkeypatch.setattr(lg, "BASELINE_PATH", path)
        monkeypatch.setattr(lg, "load_corpus", lambda p=None: self.CORPUS)
        monkeypatch.setattr(lg, "replay_corpus", lambda rows, n=25, seed=1, progress=None: [
            _result(r["id"], lg.REPRODUCED if r["id"] in reproduced else lg.NOT_REPRODUCED, fails=["turns"])
            for r in rows])
        return path

    def test_pass_when_every_listed_row_reproduces(self, monkeypatch, tmp_path):
        self._patch(monkeypatch, tmp_path, ["r1"], {"r1", "r2"})
        res = lg.run()
        assert res["ok"] and res["verdict"]["improved"] == ["r2"]

    def test_fail_when_a_listed_row_drops(self, monkeypatch, tmp_path):
        self._patch(monkeypatch, tmp_path, ["r1", "r2"], {"r1"})
        res = lg.run()
        assert not res["ok"] and res["verdict"]["dropped"] == ["r2"]

    def test_no_baseline_file_fails_until_it_is_created_deliberately(self, monkeypatch, tmp_path):
        path = self._patch(monkeypatch, tmp_path, None, {"r1"})
        assert lg.run()["ok"] is False and not path.exists()
        res = lg.run(update=True)
        assert res["ok"] and json.loads(path.read_text(encoding="utf-8"))["reproduced"] == ["r1"]

    def test_accept_improved_only_adds_and_never_removes(self, monkeypatch, tmp_path):
        path = self._patch(monkeypatch, tmp_path, ["r1", "r2"], {"r1", "r3"})
        res = lg.run(update=True)
        assert json.loads(path.read_text(encoding="utf-8"))["reproduced"] == ["r1", "r2", "r3"]
        assert not res["ok"] and res["verdict"]["dropped"] == ["r2"]          # r2 is still listed, still failing

    def test_the_definition_is_the_first_key_of_the_baseline_document(self):
        doc = lg.baseline_document([], self.CORPUS, 25, 1, ["r1"])
        assert list(doc)[0] == "_definition" and doc["_definition"] == lg.DEFINITION

    # ---- Stage 8R R1: source tags through run()
    def _patch_tagged(self, monkeypatch, tmp_path, baseline_doc, reproduced, tags):
        path = tmp_path / "lab_baseline.json"
        path.write_text(json.dumps(baseline_doc), encoding="utf-8")
        monkeypatch.setattr(lg, "BASELINE_PATH", path)
        monkeypatch.setattr(lg, "load_corpus", lambda p=None: self.CORPUS)

        def replay(rows, n=25, seed=1, progress=None):
            out = []
            for r in rows:
                res = _result(r["id"], lg.REPRODUCED if r["id"] in reproduced else lg.NOT_REPRODUCED, fails=["turns"])
                res.tag = tags.get(r["id"], {"source": False, "source_of": [], "answered_by": "deterministic_law"})
                out.append(res)
            return out
        monkeypatch.setattr(lg, "replay_corpus", replay)
        return path

    @staticmethod
    def _tag(key, value, n=1):
        return {"source": True, "loo": True, "answered_by": "deterministic_law",
                "source_of": [{"key": key, "n_rows": n, "kind": "SOURCE", "value": value, "source": True,
                               "loo": "cannot be solved without the row (1 of 1)"}]}

    def test_tag_sources_refreshes_the_tags_and_adds_no_id(self, monkeypatch, tmp_path):
        doc = lg.baseline_document([], self.CORPUS, 25, 1, ["r1"])
        tags = {"r1": self._tag("G_w Infantry T7", 14.285)}
        path = self._patch_tagged(monkeypatch, tmp_path, doc, {"r1", "r2"}, tags)
        res = lg.run(tag_sources=True)
        written = json.loads(path.read_text(encoding="utf-8"))
        assert written["reproduced"] == ["r1"]                                  # r2 IMPROVED, not added
        assert written["row_tags"]["r1"]["source"] is True and written["source_counts"] == {"source": 1, "evidence": 0}
        assert written["row_tags"]["r1"]["source_of"][0]["value"] == 14.285     # the cell value is stored
        assert written["source_drops_accepted"] == {} and written["_source_rule"] == lg.SOURCE_RULE
        assert res["ok"] and res["verdict"]["improved"] == ["r2"]

    def test_a_dated_retirement_is_not_honoured_while_the_source_cell_is_unchanged(self, monkeypatch, tmp_path):
        # eval-R1 condition 3: the stored value equals the table's current G_w(Infantry, T7)
        from wos_sim.formula_research import stage6_tables as t6
        tags = {"r1": self._tag("G_w Infantry T7", t6.g_w("Infantry", 7)[0])}
        doc = lg.baseline_document([], self.CORPUS, 25, 1, ["r1", "r2"], row_tags=tags)
        self._patch_tagged(monkeypatch, tmp_path, doc, {"r2"}, tags)
        res = lg.run()
        assert not res["ok"] and res["verdict"]["dropped_source"] == ["r1"]
        doc["source_drops_accepted"] = {"r1": {"date": "2026-10-03", "reason": "the cell was re-measured (T8)"}}
        self._patch_tagged(monkeypatch, tmp_path, doc, {"r2"}, tags)
        res = lg.run()
        assert not res["ok"] and res["verdict"]["blocking"] == ["r1"]           # FAILS like an evidence drop
        assert "r1" in res["verdict"]["acceptances_refused"]

    def test_a_dated_retirement_is_honoured_when_the_source_cell_has_a_new_value(self, monkeypatch, tmp_path):
        tags = {"r1": self._tag("G_w Infantry T7", 13.5)}                       # stored: the value BEFORE a re-measure
        doc = lg.baseline_document([], self.CORPUS, 25, 1, ["r1", "r2"], row_tags=tags)
        doc["source_drops_accepted"] = {"r1": {"date": "2026-10-03", "reason": "the cell was re-measured (T8)"}}
        self._patch_tagged(monkeypatch, tmp_path, doc, {"r2"}, tags)
        res = lg.run()
        assert res["ok"] and res["verdict"]["dropped_source_accepted"] == ["r1"]

    def test_print_ratchet_reports_source_and_evidence_separately(self, monkeypatch, tmp_path, capsys):
        tags = {"r1": self._tag("G_w Infantry T7", 14.285)}
        doc = lg.baseline_document([], self.CORPUS, 25, 1, ["r1", "r2"], row_tags=tags)
        self._patch_tagged(monkeypatch, tmp_path, doc, {"r1", "r2", "r3"}, {**tags, "r3": tags["r1"]})
        res = lg.run()
        lg.print_ratchet(res["verdict"], res["results"], res["corpus"], res["baseline"])
        out = capsys.readouterr().out
        assert "SOURCE rows" in out and "1/1 reproduce" in out and "EVIDENCE rows: 1/1" in out
        assert "IMPROVED [SOURCE]   r3" in out

    def test_the_real_battles_are_not_consulted_by_the_gate(self, monkeypatch, tmp_path):
        self._patch(monkeypatch, tmp_path, ["r1"], {"r1"})

        def boom(*a, **k):
            raise AssertionError("the lab gate must not run the real battles")
        monkeypatch.setattr(lg, "real_battle_rows", boom)
        assert lg.run()["ok"]


# ----------------------------------------------------------------------------------------------- leave-one-out sources
class TestLeaveOneOut:
    """eval-R1 condition 3 (2026-10-02): SOURCE = leave-one-out (lab_gate.SOURCE_RULE), on real corpus rows."""

    K_ROW = "FarSeer_1v1_T1InfvT1Inf_AttInfA+257.7D+186.6L+0.0H+0.0_DefInfA+19.6"

    @staticmethod
    def _replayed(prefix):
        corpus = lg.load_corpus()
        row = next(r for r in corpus["rows"] if r["id"].startswith(prefix))
        return corpus, row, lg.replay_row(row)

    def test_the_replay_gives_a_membership_tag_with_the_cell_value(self):
        _corpus, _row_, res = self._replayed(self.K_ROW)
        assert res.status == lg.REPRODUCED and res.tag["loo"] is False and res.tag["source"] is None
        e = res.tag["source_of"][0]
        assert (e["key"], e["n_rows"], e["kind"], e["value"]) == ("K Inf->Inf", 39, "SOURCE", 12.524)

    def test_one_of_39_in_a_median_that_still_reproduces_without_it_is_evidence(self):
        corpus, row, res = self._replayed(self.K_ROW)
        tag = lg.loo_tag(row, res.tag, rows=corpus["rows"])
        e = tag["source_of"][0]
        assert tag["source"] is False and tag["loo"] is True and e["source"] is False
        assert abs(e["loo_value"] / 12.524 - 1) < 0.001 and "still reproduces" in e["loo"]

    def test_the_same_row_is_source_when_the_cell_solved_without_it_no_longer_reproduces_it(self, monkeypatch):
        corpus, row, res = self._replayed(self.K_ROW)
        full = lg._derived(corpus["rows"])
        orig = lg.resolve_cell
        monkeypatch.setattr(lg, "resolve_cell", lambda key, d: orig(key, d) * (1.0 if d is full else 1.01))
        tag = lg.loo_tag(row, res.tag, rows=corpus["rows"], derived_all=full)
        assert tag["source"] is True and "no longer reproduces" in tag["source_of"][0]["loo"]

    def test_a_cell_with_one_source_row_cannot_be_solved_without_it(self):
        corpus, row, res = self._replayed("H11_")
        tag = lg.loo_tag(row, res.tag, rows=corpus["rows"])
        assert tag["source"] is True and tag["source_of"][0]["loo"].startswith("cannot be solved without the row")

    def test_a_cell_or_rule_no_repo_function_re_solves_stays_source(self):
        corpus = lg.load_corpus()
        tag = {"source": None, "loo": False, "answered_by": "deterministic_law",
               "source_of": [{"key": "rule pooling C", "n_rows": 4, "kind": "SOURCE", "value": {}}]}
        out = lg.loo_tag(corpus["rows"][0], tag, rows=corpus["rows"])
        assert out["source"] is True and "kept SOURCE" in out["source_of"][0]["loo"]

    def test_the_current_cell_values_are_read_from_the_tables(self):
        from wos_sim.formula_research import stage6_tables as t6
        assert lg.current_cell_value("K Inf->Inf") == t6.K("Infantry", "Infantry")[0] == 12.524
        assert lg.current_cell_value("G_w Infantry T7") == 14.285
        assert lg.current_cell_value("G_l Lancer T2") == 0.654
        assert lg.current_cell_value("G_w_pair Inf T10FC2->Inf T9") == 16.658
        assert lg.current_cell_value("G_w_pair Inf T9FC2->Inf T8") == "removed"
        assert lg.current_cell_value("rule pooling C") is lg._UNKNOWN

    def test_an_acceptance_on_an_unreadable_cell_or_an_evidence_row_is_refused(self):
        entry = {"date": "2026-10-03", "reason": "r"}
        base = {"row_tags": {"a": {"source": True, "source_of": [{"key": "rule pooling C", "source": True, "value": {}}]},
                             "b": {"source": False, "source_of": []}},
                "source_drops_accepted": {"a": entry, "b": entry}}
        honoured, refused = lg.honoured_source_drops(base)
        assert honoured == {} and set(refused) == {"a", "b"}


# ----------------------------------------------------------------------------------------------- IMPOSSIBLE (report only)
class TestImpossibleFlag:
    @pytest.mark.parametrize("frac,n,expected", [(0.0, 200, True), (0.0, 400, True), (0.0, 199, False),
                                                 (0.005, 200, False), (1.0, 200, False)])
    def test_the_real_winner_winning_none_of_at_least_200_runs(self, frac, n, expected):
        assert lg.is_impossible(frac, n) is expected

    def test_real_winner_own_uses_the_raw_simulated_hold_rate(self):
        r = lg.real_battle_row("RAW_X", "own", _fake_forecast(0.34, sim_hold=0.0), 200)
        assert r["real_frac"] == 0.0 and r["impossible"] and r["p_win"] == 0.34

    def test_real_winner_enemy_is_the_complement(self):
        r = lg.real_battle_row("T12_X", "enemy", _fake_forecast(0.75, sim_hold=1.0), 200)
        assert r["real_frac"] == 0.0 and r["impossible"]
        r = lg.real_battle_row("T12_X", "enemy", _fake_forecast(0.75, sim_hold=0.99), 200)
        assert r["real_frac"] == pytest.approx(0.01) and not r["impossible"]

    def test_without_a_hold_rate_the_displayed_p_is_used(self):
        r = lg.real_battle_row("X", "own", _fake_forecast(0.0, sim_hold=None), 200)
        assert r["impossible"]

    def test_the_real_battle_table_is_always_at_least_200_runs(self):
        seen = []

        def fake_predict(own, enemy, n, seed, params=None):
            seen.append(n)
            return _fake_forecast(0.9, sim_hold=1.0)
        scen = {"own": serialize.profile_to_dict(SideProfile()), "enemy": serialize.profile_to_dict(SideProfile(role="garrison"))}
        with mock.patch("wos_sim.normalize_reports.golden_anchors", lambda: [("A", scen, {"real_winner": "own"})]), \
                mock.patch("wos_sim.predictor.api.predict", fake_predict):
            rows = lg.real_battle_rows(n=10)
        assert seen == [200] and rows[0]["n"] == 200


class TestConfidentWrongReport:
    """Display honesty stays visible (the equivalent of the retired TestSilentMissDetector): the real-battle table lists
    every CONFIDENT WRONG headline.  REPORT ONLY: nothing here, and nothing about the real battles, blocks."""

    @pytest.mark.parametrize("real,p,flagged,expected", [
        ("own", 0.0, False, True),        # RAW_03: real winner own, headline 0.000, unflagged
        ("own", 0.34, False, True),
        ("own", 0.34, True, False),       # the same wrong side, but honestly flagged as a coin flip
        ("own", 0.5, False, False),       # exactly 0.5 is on neither side
        ("own", 0.75, False, False),      # right side
        ("enemy", 0.99, False, True),
        ("enemy", 0.75, True, False),
        ("enemy", 0.25, False, False),
        ("enemy", 0.5, False, False),
    ])
    def test_wrong_side_of_half_and_not_flagged(self, real, p, flagged, expected):
        assert lg.is_confident_wrong(real, p, flagged) is expected

    def _rows(self, wrong_id, near_even, confidence):
        """The 13 real anchors through the real wiring with a stub facade: everyone right and decisive except wrong_id."""
        from wos_sim.normalize_reports import golden_anchors
        real = {aid: exp["real_winner"] for aid, _s, exp in golden_anchors()}
        order = iter(real)

        def fake_predict(own, enemy, n, seed, params=None):
            aid = next(order)
            right = 0.9 if real[aid] == "own" else 0.1
            if aid == wrong_id:
                p, ne, conf = 1.0 - right, near_even, confidence
                note = "Turn-by-turn skill engine; this battle is not near-even."       # the directional note's text
            else:
                p, ne, conf, note = right, False, "directional", "directional"
            return SimpleNamespace(
                p_win=SimpleNamespace(p=p), rounds={"win": SimpleNamespace(median=9.0), "loss": SimpleNamespace(median=9.0)},
                army_losses={"own": SimpleNamespace(median=50.0)}, engine_note=note, near_even=ne, confidence=conf,
                sim_hold_rate=SimpleNamespace(p=p))
        with mock.patch("wos_sim.predictor.api.predict", fake_predict):
            return lg.real_battle_rows()

    def test_the_detector_finds_a_confident_wrong_headline(self):
        rows = self._rows("RAW_01", False, "directional")
        assert [r["id"] for r in rows if r["confident_wrong"]] == ["RAW_01"]
        out = []
        lg.print_real_report(rows, out=out.append)
        text = "\n".join(out)
        assert "CONFIDENT-WRONG" in text and "CONFIDENT WRONG headline" in text and "RAW_01 at" in text

    def test_a_flagged_coin_flip_on_the_wrong_side_is_honest(self):
        rows = self._rows("RAW_01", True, "coin_flip")
        assert [r["id"] for r in rows if r["confident_wrong"]] == []
        assert [r["id"] for r in rows if r["flagged"]] == ["RAW_01"]
        out = []
        lg.print_real_report(rows, out=out.append)
        text = "\n".join(out)
        assert "FLAGGED" in text
        assert "not flagged as a coin flip): none" in text

    def test_the_flag_comes_from_the_forecast_fields_not_the_note_text(self):
        # the directional note contains "not near-even"; a note-text match would have called every miss flagged
        rows = self._rows("RAW_01", False, "directional")
        assert not [r for r in rows if r["id"] == "RAW_01"][0]["flagged"]

    def test_it_never_blocks(self, monkeypatch, capsys):
        rows = self._rows("RAW_01", False, "directional")
        assert any(r["confident_wrong"] for r in rows)
        monkeypatch.setattr(lg, "run", lambda update=False, **k: {
            "ok": True, "results": [_result("a", lg.REPRODUCED)], "baseline": {"reproduced": ["a"], "corpus": {}},
            "corpus": {"rows": [], "generated_at": None},
            "verdict": {"ok": True, "dropped": [], "missing_from_corpus": [], "improved": []}})
        monkeypatch.setattr(lg, "real_battle_rows", lambda *a, **k: rows)
        monkeypatch.setattr(backtest, "_composition_rows", lambda: [("mirror (inf v inf)", 58.0, 30.2)])
        assert backtest.main([]) == 0
        assert "CONFIDENT WRONG headline" in capsys.readouterr().out


class TestBacktestVerdict:
    """backtest.main: the verdict is the ratchet and nothing else."""

    def _run(self, monkeypatch, *, dropped=(), improved=(), baseline=True, real_all_impossible=False):
        repro = lg.REPRODUCED
        results = [_result("a", repro), _result("b", repro)]
        verdict = None if not baseline else {"ok": not dropped, "dropped": list(dropped),
                                              "missing_from_corpus": [], "improved": list(improved)}
        base = {"reproduced": ["a", "b"], "corpus": {}} if baseline else None
        monkeypatch.setattr(lg, "run", lambda update=False, **k: {
            "ok": verdict is not None and verdict["ok"], "results": results, "verdict": verdict,
            "baseline": base, "corpus": {"rows": [], "generated_at": None}})
        real = [{"id": "RAW_X", "real": "own", "n": 200, "real_frac": 0.0 if real_all_impossible else 1.0,
                 "median_turns": None, "p_win": 0.1, "impossible": real_all_impossible, "flagged": False,
                 "confident_wrong": real_all_impossible}]
        monkeypatch.setattr(lg, "real_battle_rows", lambda *a, **k: real)
        monkeypatch.setattr(backtest, "_composition_rows", lambda: [("mirror (inf v inf)", 58.0, 30.2)])
        return backtest.main([])

    def test_pass_prints_improved_rows(self, monkeypatch, capsys):
        assert self._run(monkeypatch, improved=["c"]) == 0
        out = capsys.readouterr().out
        assert "VERDICT: PASS" in out and "IMPROVED" in out and "c" in out

    def test_a_dropped_row_fails_the_verdict(self, monkeypatch, capsys):
        assert self._run(monkeypatch, dropped=["b"]) == 1
        out = capsys.readouterr().out
        assert "VERDICT: FAIL" in out and "DROPPED" in out

    def test_missing_baseline_fails(self, monkeypatch, capsys):
        assert self._run(monkeypatch, baseline=False) == 1
        assert "VERDICT: FAIL" in capsys.readouterr().out

    def test_impossible_real_battles_are_printed_and_do_not_change_the_verdict(self, monkeypatch, capsys):
        assert self._run(monkeypatch, real_all_impossible=True) == 0
        out = capsys.readouterr().out
        assert "IMPOSSIBLE" in out and "VERDICT: PASS" in out


# ----------------------------------------------------------------------------------------------- corpus row -> profiles
CORPUS_ROWS = {r["id"]: r for r in lg.load_corpus()["rows"]}


def _side(cls="Infantry", tier=1, fc=None, count=1, panel=None, eff=None, heroes=(), survivors=0):
    return {"name": None,
            "classes": [{"cls": cls, "tier": tier, "fc": fc, "count": count, "base": None,
                         "panel_pct": panel, "eff": eff}],
            "heroes": [{"hero": h, "slot": s, "name": "n", "level": lv, "triggers": 1, "kills": 0} for h, s, lv in heroes],
            "casualties": {"troops": count, "losses": 0, "injured": 0, "lightly_injured": 0,
                           "survivors": survivors, "kills": None}}


FULL_PANEL = {"Attack": 100.0, "Defense": 100.0, "Lethality": 10.0, "Health": 10.0}


class TestConverter:
    def test_a_complete_recorded_panel_is_read_as_fractions(self):
        prof, how = lg.side_profile(_side(panel={"Attack": 188.6, "Defense": 186.6, "Lethality": 0.0, "Health": 0.0}), "rally")
        assert how == "panel" and prof.panel[("Infantry", "Attack")] == pytest.approx(1.886)
        assert prof.panel[("Infantry", "Lethality")] == 0.0 and prof.panel[("Infantry", "Health")] == 0.0   # a recorded 0.0
        assert prof.panel_is_final and prof.stats_mode == "scouted"
        assert prof.formation_counts["Infantry"] == 1 and prof.troops_total == 1
        assert prof.quality["Infantry"].tier == 1 and prof.quality["Infantry"].fc == 1     # fc None = ordinary = FC1

    @pytest.mark.parametrize("panel,role,why", [
        ({"Attack": 188.6, "Defense": 186.6}, "rally", "panel stat not captured: attacker Lethality, Health"),
        ({"Attack": 100.0, "Defense": 100.0, "Lethality": 5.0}, "garrison", "panel stat not captured: defender Health"),
        ({"Attack": 100.0, "Defense": None, "Lethality": 5.0, "Health": 5.0}, "rally", "panel stat not captured: attacker Defense"),
        ({"Attack": 0.0, "Defense": 0.0}, "garrison", "panel stat not captured: defender Lethality, Health"),
    ])
    def test_a_stat_the_report_did_not_capture_is_not_taken_as_base(self, panel, role, why):
        with pytest.raises(lg.NotExpressible, match=why):
            lg.side_profile(_side(panel=panel), role)
        # not even when the row carries effective stats, unless it is a NanoMart ledger row
        with pytest.raises(lg.NotExpressible, match="panel stat not captured"):
            lg.side_profile(_side(panel=panel, eff={"A": 1.0, "D": 4.0, "L": 1.0, "H": 6.0}), role, "json")

    def test_no_panel_at_all_names_all_four_stats(self):
        with pytest.raises(lg.NotExpressible, match="attacker Attack, Defense, Lethality, Health"):
            lg.side_profile(_side(panel=None, eff=None), "rally")

    @staticmethod
    def _ledger_eff(tier, mult):
        from wos_sim.models import StatType, TroopType
        from wos_sim.predictor.construct import tier_base
        base = tier_base(tier, 1, TroopType.INFANTRY)
        return {"A": round(base[StatType.ATTACK] * mult["A"], 3), "D": round(base[StatType.DEFENSE] * mult["D"], 3),
                "L": base[StatType.LETHALITY], "H": base[StatType.HEALTH]}

    def test_the_nanomart_ledger_panel_is_the_exact_inversion_of_its_recorded_effective_stats(self):
        eff = self._ledger_eff(6, {"A": 1.022, "D": 1.002})
        prof, how = lg.side_profile(_side(tier=6, eff=eff), "rally", lg.LEDGER_SOURCE)
        assert how == "effective stats"
        assert prof.panel[("Infantry", "Attack")] == pytest.approx(0.022)
        assert prof.panel[("Infantry", "Defense")] == pytest.approx(0.002)
        assert prof.panel[("Infantry", "Lethality")] == 0.0 and prof.panel[("Infantry", "Health")] == 0.0
        # the forward model gives the recorded stats back
        from wos_sim.models import StatType, TroopType
        from wos_sim.predictor.construct import tier_base
        base = tier_base(6, 1, TroopType.INFANTRY)
        assert base[StatType.ATTACK] * (1 + prof.panel[("Infantry", "Attack")]) == pytest.approx(eff["A"], abs=5e-4)

    def test_a_ledger_row_with_a_partial_panel_still_inverts_from_its_effective_stats(self):
        eff = self._ledger_eff(1, {"A": 1.022, "D": 1.002})
        prof, how = lg.side_profile(_side(panel={"Attack": 2.2, "Defense": 0.2}, eff=eff), "garrison", lg.LEDGER_SOURCE)
        assert how == "effective stats" and prof.panel[("Infantry", "Health")] == 0.0

    def test_ledger_effective_stats_that_are_not_an_exact_inversion_are_not_expressible(self):
        eff = self._ledger_eff(6, {"A": 1.0237, "D": 1.0})
        with pytest.raises(lg.NotExpressible, match="not exact"):
            lg.side_profile(_side(tier=6, eff=eff), "rally", lg.LEDGER_SOURCE)

    def test_every_nanomart_ledger_row_inverts_exactly(self):
        ledger = [r for r in CORPUS_ROWS.values() if r["source_kind"] == lg.LEDGER_SOURCE]
        assert len(ledger) == 70
        for r in ledger:
            lg.row_matchup(r)                      # raises NotExpressible if any row failed the round trip

    def test_no_expressible_row_outside_the_ledger_has_an_uncaptured_panel_stat(self):
        n = 0
        for r in CORPUS_ROWS.values():
            if r["source_kind"] == lg.LEDGER_SOURCE:
                continue
            try:
                lg.row_matchup(r)
            except lg.NotExpressible:
                continue
            for side in ("attacker", "defender"):
                for c in r[side]["classes"]:
                    assert c["panel_pct"] and all(c["panel_pct"].get(s) is not None
                                                  for s in ("Attack", "Defense", "Lethality", "Health")), r["id"]
            n += 1
        assert n > 100

    @pytest.mark.parametrize("side,why", [
        ({"classes": [], "heroes": [], "casualties": {}}, "deployed class not recorded"),
        (_side(tier=None, panel=FULL_PANEL), "tier not recorded"),
        (_side(heroes=[("Gatot", "Skill 2 (joiner 1; not separately reported)", 1)], panel=FULL_PANEL), "joiner"),
        (_side(heroes=[("Nobody", "Skill 1", 1)], panel=FULL_PANEL), "not in the app's hero catalog"),
    ])
    def test_not_expressible_reasons(self, side, why):
        with pytest.raises(lg.NotExpressible, match=why):
            lg.side_profile(side, "rally")

    def test_beast_and_manual_rows_are_not_expressible(self):
        row = {"id": "b", "flags": ["beast_mapping_assumed"], "attacker": _side(panel=FULL_PANEL), "defender": _side(panel=FULL_PANEL)}
        with pytest.raises(lg.NotExpressible, match="beast"):
            lg.row_matchup(row)
        row["flags"] = ["manual_no_panel_captured"]
        with pytest.raises(lg.NotExpressible, match="manual"):
            lg.row_matchup(row)

    def test_the_corpus_spelling_norah_is_the_catalogs_nora(self):
        prof, _ = lg.side_profile(_side(panel=FULL_PANEL, heroes=[("Norah", "Skill 1", 1)]), "garrison")
        assert prof.lead_heroes == {"Infantry": "Nora"} and prof.hero_levels == {"Nora": [1, None, None]}

    def test_a_hero_level_outside_one_to_five_is_not_a_skill_level_and_stays_unrecorded(self):
        prof, _ = lg.side_profile(_side(panel=FULL_PANEL, heroes=[("Gordon", "Skill 1", 64), ("Gordon", "Skill 2", 2)]), "rally")
        assert prof.hero_levels == {"Gordon": [None, 2, None]}

    def test_a_hero_takes_the_slot_of_the_troops_that_are_deployed(self):
        # Gatot (an Infantry hero) on Infantry; Vulcanus (a Marksman hero) on an Infantry-only side captains the Infantry
        # (the router snapshot's convention); a Gatot + Vulcanus Infantry/Marksman side keeps each in its own class slot
        p, _ = lg.side_profile(_side(panel=FULL_PANEL, heroes=[("Vulcanus", "Skill 1", 3)]), "rally")
        assert p.lead_heroes == {"Infantry": "Vulcanus"}
        mixed = _side(panel=FULL_PANEL, heroes=[("Gatot", "Skill 1", 1), ("Vulcanus", "Skill 1", 1)])
        mixed["classes"].append(dict(mixed["classes"][0], cls="Marksman", count=4))
        p, _ = lg.side_profile(mixed, "garrison")
        assert p.lead_heroes == {"Infantry": "Gatot", "Marksman": "Vulcanus"}
        assert p.formation_counts == {"Infantry": 1.0, "Lancer": 0.0, "Marksman": 4.0} and p.troops_total == 5

    def test_two_heroes_for_one_slot_use_their_own_class_slot(self):
        p, _ = lg.side_profile(_side(panel=FULL_PANEL, heroes=[("Gatot", "Skill 1", 1), ("Lloyd", "Skill 1", 1)]), "rally")
        assert p.lead_heroes == {"Infantry": "Gatot", "Lancer": "Lloyd"}

    def test_the_attacker_is_the_rally_and_the_defender_the_garrison(self):
        row = {"id": "x", "flags": [], "attacker": _side(panel=FULL_PANEL), "defender": _side(panel=FULL_PANEL)}
        m, _ = lg.row_matchup(row)
        assert m.own.role == "rally" and m.enemy.role == "garrison" and m.own_is_attacker

    def test_every_expressible_corpus_row_is_accepted_by_the_apps_own_validation(self):
        from wos_sim.predictor import validate
        n = 0
        for row in CORPUS_ROWS.values():
            try:
                m, _ = lg.row_matchup(row)
            except lg.NotExpressible:
                continue
            validate.validate_matchup(m)
            n += 1
        assert n > 190


# ----------------------------------------------------------------------------------------------- the real thing
BASELINE = lg.load_baseline()


class TestBaselineFile:
    def test_the_file_exists_and_starts_with_the_definition(self):
        assert BASELINE is not None, "wos_sim/data/lab_baseline.json missing (py -m wos_sim.backtest --accept-improved)"
        assert list(BASELINE)[0] == "_definition"
        assert BASELINE["_definition"] == lg.DEFINITION
        assert "2026-10-02" in BASELINE["established"]

    def test_every_listed_id_is_unique_sorted_and_in_the_corpus(self):
        ids = BASELINE["reproduced"]
        assert ids == sorted(set(ids)) and ids
        assert set(ids) <= set(CORPUS_ROWS)

    def test_every_listed_id_carries_a_source_tag(self):
        # Stage 8R R1 (design v2.1 ratchet rule 1), leave-one-out (eval-R1 condition 3)
        tags = BASELINE["row_tags"]
        assert sorted(tags) == BASELINE["reproduced"]
        assert BASELINE["_source_rule"] == lg.SOURCE_RULE and BASELINE["source_drops_accepted"] == {}
        n_src = sum(1 for t in tags.values() if t["source"])
        assert BASELINE["source_counts"] == {"source": n_src, "evidence": len(tags) - n_src}
        for rid, t in tags.items():
            assert t["loo"] is True, rid
            assert t["source"] == any(e["source"] for e in t["source_of"]), rid
            for e in t["source_of"]:
                assert e["n_rows"] >= 1 and e["kind"] in ("SOURCE", "CONSTRUCTION") and "value" in e and e["loo"]
        h11 = [t for i, t in tags.items() if i.startswith("H11_")][0]
        assert h11["source"] and h11["source_of"][0]["key"] == "G_w_pair Inf T10FC2->Inf T9"
        assert h11["source_of"][0]["n_rows"] == 1 and h11["source_of"][0]["value"] == 16.658    # 1 of 1, value kept
        h10 = [t for i, t in tags.items() if i.startswith("H10_")][0]
        assert not h10["source"]                                     # uses the H11 cell: evidence for it
        farseer = [t for i, t in tags.items() if i.startswith("FarSeer_1v1_T1InfvT1Inf")]
        # 1 of the 39 rows of the K(Inf->Inf) median: K re-solved without the row still reproduces it -> EVIDENCE
        assert len(farseer) == 10 and not any(t["source"] for t in farseer)
        assert all(t["source_of"][0]["key"] == "K Inf->Inf" and t["source_of"][0]["n_rows"] == 39 for t in farseer)
        assert n_src <= 14

    def test_the_two_newest_lab_ladders_are_in_the_corpus_and_in_the_gate(self):
        ladder = {i: r for i, r in CORPUS_ROWS.items() if r["folder"] in (
            "Health_Eleanora_Patrick_2026-10-01", "Ahmose_ViperFormation_2026-10-02")}
        assert sorted(i[:4].rstrip("_") for i in ladder) == sorted(
            [f"H{n:02d}" for n in range(1, 12)] + [f"AV{n:02d}" for n in range(1, 4)])
        results = {r.id[:4].rstrip("_"): r for r in lg.replay_corpus(list(ladder.values()))}
        assert all(r.status != lg.NOT_EXPRESSIBLE for r in results.values())          # all 14 are scored
        # the router decides H10 and H11 (winner and turns); H01-H09 and AV01-AV03 abstain and the army engine answers
        for k in ("H10", "H11"):
            assert results[k].status == lg.REPRODUCED and results[k].answer.path == "deterministic_law"
        for k, r in results.items():
            if k not in ("H10", "H11"):
                assert r.answer.path != "deterministic_law", k
        assert {i for i in BASELINE["reproduced"] if i[:4].rstrip("_") in ("H10", "H11")} == {
            i for i in ladder if i[:4].rstrip("_") in ("H10", "H11")}

    def test_the_golden_baseline_is_a_marked_historical_record(self):
        gb = json.loads((lg.HERE / "data" / "golden_baseline.json").read_text(encoding="utf-8"))
        assert "_NOT_A_GATE_SINCE_2026-10-02" in gb and "locked_pass" in gb        # content kept, status stated
        import wos_sim.eval_reports as er
        assert not hasattr(er, "golden_regression")                                 # nothing gates on it any more

    def test_the_report_flag_reads_the_forecast_fields_not_the_note_text(self):
        # kept from the retired silent-miss test: the 13-battle table's near-even flag must come from the Forecast's own
        # flag fields (the directional note says "not near-even")
        def fake(near_even, confidence):
            return SimpleNamespace(
                p_win=SimpleNamespace(p=0.99), army_losses={"own": SimpleNamespace(median=50.0)},
                engine_note="Turn-by-turn skill engine; this battle is not near-even.", near_even=near_even,
                confidence=confidence)
        with mock.patch.object(eval_reports.api, "predict", lambda *a, **k: fake(False, "directional")):
            assert {r["near_even"] for r in eval_reports.evaluate(n=1)} == {"-"}
        with mock.patch.object(eval_reports.api, "predict", lambda *a, **k: fake(True, "coin_flip")):
            assert {r["near_even"] for r in eval_reports.evaluate(n=1)} == {"Y"}


class TestTheGateOnTheCorpus:
    def test_every_baseline_row_still_reproduces_through_the_production_facade(self):
        res = lg.run()
        v = res["verdict"]
        assert v is not None
        assert v["ok"], (f"lab rows no longer reproduced: {v['dropped']} (missing from the corpus: "
                         f"{v['missing_from_corpus']}). Fix the mechanic, never the baseline.")

    def test_a_facade_that_stopped_reproducing_fails_the_gate(self, monkeypatch):
        # mutation check: a facade that names the attacker at turn 1 for everything must drop baseline rows
        monkeypatch.setattr(lg, "facade_answer", lambda m, n=lg.N_RUNS, seed=lg.SEED: _ans(
            winner="attacker", turns=1.0, sa=1.0, sd=0.0, p=1.0))
        res = lg.run()
        assert not res["ok"] and res["verdict"]["dropped"]

    def test_the_status_counts_add_up_and_every_family_is_reported(self):
        results = lg.replay_corpus(list(CORPUS_ROWS.values())[:20])
        assert sum(sum(c.values()) for c in lg.counts_by_folder(results).values()) == 20
        assert {r.status for r in results} <= set(lg.STATUSES)


# ----------------------------------------------------------------------------------------------- Stage 8R R4b rows
ARMY_FOLDER = "ArmyScale_FullPanel_2026-07"
LADDER_FOLDER = "PvPLadder_v9_2026-07-04"


class TestRelativeOnlyRows:
    """Stage 8R R4b: rows whose panels were never captured are listed in their own status and never scored
    absolutely; the REPRODUCED definition is unchanged."""

    def test_a_relative_only_row_has_its_own_status_and_never_reaches_the_facade(self, monkeypatch):
        def boom(*a, **k):
            raise AssertionError("the facade must not be called for a relative-only row")
        monkeypatch.setattr(lg, "facade_answer", boom)
        monkeypatch.setattr(lg, "row_matchup", boom)
        row = dict(_row(sa=5, sd=0), row_kind="relative_only",
                   relative_only={"evidence_role": "evidence"})
        r = lg.replay_row(row)
        assert r.status == lg.RELATIVE_ONLY and r.answer is None and r.fails == []
        assert r.detail.startswith(lg.RELATIVE_ONLY_LABEL)
        assert lg.RELATIVE_ONLY_LABEL == ("RELATIVE ONLY (scored by the R5 acceptance script, not by the absolute "
                                          "definition)")

    def test_relative_only_is_never_a_miss_never_not_expressible_and_never_ratcheted(self):
        rows = [r for r in CORPUS_ROWS.values() if r.get("row_kind") == "relative_only"]
        results = lg.replay_corpus(rows)
        assert results and {r.status for r in results} == {lg.RELATIVE_ONLY}
        c = lg.counts_by_folder(results)
        assert all(cnt[lg.NOT_EXPRESSIBLE] == 0 and cnt[lg.NOT_REPRODUCED] == 0 and cnt[lg.REPRODUCED] == 0
                   for cnt in c.values())
        v = lg.ratchet_verdict([], [r.id for r in results if r.status == lg.REPRODUCED], CORPUS_ROWS)
        assert v["improved"] == []
        assert not set(BASELINE["reproduced"]) & {r["id"] for r in rows}
        out = []
        lg.print_lab_report(results, {"rows": rows, "generated_at": None}, None, out=out.append)
        text = "\n".join(out)
        assert f"{lg.RELATIVE_ONLY}: {len(rows)}" in text and lg.RELATIVE_ONLY_LABEL in text

    def test_the_v9_ladders_are_relative_only_with_one_source_rung_and_no_stored_constant(self):
        ladder = {i: r for i, r in CORPUS_ROWS.items() if r["folder"] == LADDER_FOLDER}
        assert len(ladder) == 10 and all(r.get("row_kind") == "relative_only" for r in ladder.values())
        roles = [r["relative_only"]["evidence_role"] for r in ladder.values()]
        source = [i for i, r in ladder.items() if r["relative_only"]["evidence_role"].startswith("SOURCE")]
        assert source == [i for i in ladder if i.startswith("v9_10000v10000_")] and len(source) == 1
        assert roles.count("evidence") == 8                       # the other 50/50 rungs; the mixed point is outside
        for r in ladder.values():
            meta = r["relative_only"]
            assert "ONE strength constant" in meta["rule"] and "10k v 10k" in meta["rule"]
            assert not any(isinstance(v, (int, float)) and not isinstance(v, bool)
                           for k, v in meta.items() if k != "repeats")          # rule as metadata, never a number
            for side in ("attacker", "defender"):
                assert all(c["panel_pct"] is None and c["eff"] is None for c in r[side]["classes"])
                assert set(r[side]["casualties_by_class"]) == {c["cls"] for c in r[side]["classes"]}
        clocked = [r for r in ladder.values() if r["outcome"]["turn_method"] == "bradley_s3_proc_count"]
        assert len(clocked) == 9
        for r in clocked:
            p = r["outcome"]["clock"]["triggers"]
            assert r["outcome"]["turns_range"] == [4 * p, 4 * p + 3]


class TestArmyScaleFullPanelRows:
    """Stage 8R R4b: the army-scale lab battles with captured panels go through the normal definition."""

    def test_they_are_scored_rows_that_supersede_the_legacy_rows(self):
        army = {i: r for i, r in CORPUS_ROWS.items() if r["folder"] == ARMY_FOLDER}
        assert sorted(i.split("_")[0] for i in army) == sorted(
            ["exp1", "exp2", "exp3a", "exp4", "exp4b", "exp4c", "exp5", "exp7", "expX1", "expX2"])
        legacy = {"exp1_mirror_20k", "exp2_mirror_2k", "exp3a_lancer", "exp3b_lancer", "exp4_inf_vs_lancer",
                  "exp4b_inf_vs_lancer_mueller_updated", "exp4c_inf_vs_lancer_gordon", "exp5_inf_vs_marksman"}
        assert not legacy & set(CORPUS_ROWS)                     # retired: no battle is in the corpus twice
        assert {r["supersedes"] for r in army.values() if r.get("supersedes")} == legacy - {"exp3b_lancer"}
        assert all(r.get("provenance") and "legacy_unverified" != r["determinism"] for r in army.values())
        assert "class_inferred" in army[next(i for i in army if i.startswith("exp7_"))]["flags"]
        for r in army.values():
            assert r.get("row_kind") is None
            m, _ = lg.row_matchup(r)                             # expressible: class, tier, count, full panel
        results = lg.replay_corpus(list(army.values()))
        assert {r.status for r in results} <= {lg.REPRODUCED, lg.NOT_REPRODUCED}

    def test_the_type2_records_are_listed_and_are_not_rows(self):
        corpus = lg.load_corpus()
        recs = {r["id"]: r for r in corpus["non_type1_records"]}
        # the three R4b records are always listed; since 2026-10-08 a v2 file that declares `type: 2` (G06 in
        # Gwen_TargetDT_2026-10-08, Crystal Shield on the field) is listed the same way instead of becoming a row
        assert {"exp3b_lancer", "exp6a_mixed_20k_run1", "exp6b_mixed_20k_run2"} <= set(recs)
        assert all(r["type"] == 2 for r in recs.values()) and not set(recs) & set(CORPUS_ROWS)
        assert all(not i.startswith("G06_") for i in CORPUS_ROWS)       # a declared Type-2 file is never a row
