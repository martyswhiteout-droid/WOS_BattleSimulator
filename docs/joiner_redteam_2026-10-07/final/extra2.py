"""extra2: marginal gains of the robust S1 alternative (Gisela, Gregory, Ligeia, Nora), proc-EV primary.  MODEL-BASED."""
import json
import common as C, fmodel as F, greedy as G
if __name__ == "__main__":
    ev = C.Evaluator()
    cfg = (("proc", True), ("dominic", 0.6))
    four = [("Gisela", "Inf Def+30 Gisela/Gatot"), ("Gregory", F.G_GP), ("Ligeia", F.G_LIG), ("Nora", "Nora (I+M DT-15, DD+15)")]
    vs = C.variants("S1")
    a = G.analyse(ev, "S1", cfg, vs, four, C.candidates("primary"))
    out = {k: a[k] for k in ("gain_divisor", "gain_signed", "marginal_divisor", "marginal_signed")}
    out["runner_ups"] = a["runner_ups"][:10]
    json.dump(out, open("results_extra2.json", "w", encoding="utf-8"), indent=1)
    print(json.dumps(out, indent=1)[:2500])
    ev.close()
