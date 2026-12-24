# Gen-17 heroes (Aiden / Bertha / Eleanor): QA gate record

**What this is.** The record of the independent QA gate on the Gen-17 hero add (`PATCH_NOTES.md`, entry of 2026-12-09).
The reviewer was the `qa-gate` sub-agent. It did not write the change, it cannot edit files, and its shell is limited to
verification commands. Because the gate cannot write files, this record was written by the implementing session from the
gate's reports. Verdicts and findings are given as the gate reported them.

**Scope.** The uncommitted working tree on branch `claude/dazzling-shamir-96e280` against `HEAD 76a254f`.

**What the owner asked the gate to check.** "Have a QA-gate subagent to ensure all codification, interpretation of
skills, image capture and front-end incorporation are perfect. Do not let it pass until absolutely perfect."

**The six criteria (the same in every round).**

| | Criterion |
|---|---|
| A | Data capture: class, generation, stat block, the three expedition skills and the exclusive-gear skill of each hero, as the wiki shows them |
| B | Codification: the 34 skill rows and the stat block encode the level-5 skills correctly, field by field |
| C | Interpretation: each reading of the wiki text is the most defensible one under this repository's rules and consistent with how the same wording is treated for older heroes; open readings are stated |
| D | Image capture: the three portraits and nine icons are the right images, intact, and registered in every manifest and in the image blocklist |
| E | Front-end: the three heroes appear everywhere a hero of an earlier generation appears, and forecasts with them work end to end |
| F | Nothing else is broken or weakened: full test suite, back-test, regression, source audit; no test deleted, skipped or weakened |

**Limits of the gate (the same in every round).**
- Its shell refuses `py -m wos_sim.backtest`, `py -m wos_sim.regression` and `py -m wos_sim.skill_source_audit`, inline
  Python, scripts with arguments, and network tools. Those three gates were run by the implementing session and the
  saved outputs were handed to the gate, labelled as the implementer's. The gate read them; it did not observe the runs.
- It has no network and no browser. The wiki pages and the second reference site's page were saved by the implementing
  session and read by the gate as files. The browser checks are the implementing session's.
- It can run the test suite (`py -m pytest`), read every file (images included) and run git read commands. Scripts
  are another matter: in Round 2 its shell let one `py <script>.py` through and refused two ("unsupported wrapper
  form"), as well as `for` loops, `sha1sum`, `file`, `cut`, `sort` and `git cat-file` (in Round 4 also
  `git hash-object`; in Round 5 a command whose search pattern held a backtick; in Round 6 `git check-attr` and
  `uniq`). From Round 3 the reviewers are told to read the scripts and judge their saved outputs as documents.

---

## Round 1 (2026-12-09): FAIL

Two blocking findings, two gates the reviewer could not observe, three notes. The reviewer found the data itself right:
all 34 rows matched the wiki text at level 5, every "field for field" precedent it could print was identical, and the
stat block, portraits, icons, manifests and blocklist were correct.

| # | Kind | Finding | What was done |
|---|---|---|---|
| 1 | Blocking (E) | No test sent the Gen-17 heroes through the HTTP endpoints `/api/predict` and `/api/battle`; only the `api.predict` facade was tested. | One test added in `wos_sim/predictor/tests/test_server.py`: the trio as captains of both sides and as rally joiners through both endpoints (skill names, icons, effect texts, the widget slot by role, Skill 1 only for joiners, first triggers on turn 2), and the static mount serving the twelve images. |
| 2 | Blocking (C) | The patch notes said the text leaves "two readings" open, while the lab-engine catalogue of the same change called a third one OPEN: Bertha S2, "increasing its damage by 125 %". | Bertha S2 added as an open reading in `PATCH_NOTES.md` and `docs/HERO_KITS.md`, with the consequence in numbers: as coded the second Lancer attack counts 1.1875 strikes; read word for word it would count 2.25, about 49 % more Lancer damage over the two-turn cycle. |
| 3 | Not observed (F) | The gate could not run the back-test, the regression or the source audit (refused by its shell). | A limit of the gate, not of the change. The implementing session ran all three and handed over the outputs (results under Round 2). No production-engine file is changed by this work. |
| 4 | Not observed (F) | The full test suite had not finished when the reviewer stopped (about 96 %, no failure seen). | Run to the end by the implementing session: 1648 passed (results under Round 2). The Round 2 reviewers ran the Gen-17 test sets and not the whole suite, for the reason given under Round 2. |
| 5 | Note | The audit's `--live` mode was broken by the wiki's new page markup (the third skill's text ran on into the gear figures), nothing tested it, and the special page slugs were not shown to work at the new address. | `wos_sim/skill_source_audit.py`: live mode now reads the Expedition panel; it no longer falls back to the saved text without saying so; spaced level ladders count as first and last step. New `test_skill_source_audit.py`. Every hero's page was requested at the new address: 59 answered, Nora's had moved to another slug (`norah`) and was corrected in the scraper and the audit. Live audit over all 60 heroes: the same result as from the saved text. |
| 6 | Note | (a) `hero_generations.json`: the three heroes were appended after Zinman, out of alphabetical order. (b) `prototype/avatars/manifest.json`: Bertha and Eleanor sit before Aisling. (c) The diff is about 1,300 added lines against the policy's guide of about 400 a pull request. | (a) Fixed: the three entries are at their alphabetical places. (b) Not a defect: the scraper sorts that manifest by rarity, then generation (newest first), then name, so generation 17 comes before generation 16; unchanged. (c) Stands; most of it is tests and data. The handoff puts the choice to the owner: one commit, as Gen-16 was added (ed92484), or a split. |
| 7 | Note | "10% ." with a space before the full stop in three tooltips (Aiden S2, Bertha S1, Eleanor S1). | Cause found in the scraper (`clean_text` gave every tag the width of a space) and fixed; the three heroes were captured again; their texts are clean and the three portraits came back byte for byte the same (the scraper keeps a skill icon already on disk, so the nine icons were not fetched again then; corrected after Round 4, when all twelve images were downloaded again and matched byte for byte). Older heroes keep the stray space until the whole roster is captured again (reported, not done: `PATCH_NOTES.md`). |
| 8 | Older defect | Dominic S2's damage bonus does nothing in the army engine. | Not changed; reported in `PATCH_NOTES.md`. |
| 9 | Older defect | A chance buff with no damage packet keeps rolling after its hero's troop class has fallen (Gisela S2; Aiden S1 by parity). | Not changed; reported in `PATCH_NOTES.md`. Checked against the lab findings register afterwards. For a class the side never deployed, its row 22 has a buff with no packet of its own not tied to its class (measured on a turn-cadenced buff, Gordon S2; the lab engine reads a chance buff the same way), so there the army engine follows the lab's rule. For a class that falls during a battle nothing is measured, so that case is not known to be a defect. The record of it was reworded to say so (see the changes between the rounds). |
| 10 | Older oddity | Ahmose S3 stores an average of 0.3 against a per-trigger value of 0.6; the engine uses the per-trigger value, so behaviour is unaffected. | Not changed. Its damage-taken row stores 0.125 against 0.25 in the same way, and the engine reads 0.25 (added after Round 4). |

**What the reviewer said it could not verify in Round 1, and what Round 2 was given for it.**

| Could not verify | Given in Round 2 |
|---|---|
| Back-test, regression, source audit | The implementing session's saved outputs (the gate still cannot run them), of the tree as it stood before the last wording corrections (Round 2 says which) |
| An HTTP call with the Gen-17 heroes | The new endpoint test, which the gate can run |
| The exact chance-trigger counts quoted in the patch notes (996 and 1,231 of 2,400) | The script that prints them, runnable without arguments |
| Gisela S2's stored rows, for "field for field" with Aiden S1 | A script printing each Gen-17 skill's stored rows beside the skill it follows, every field |
| The second reference site's figures and labels | That page saved as a file |
| Whether the special page slugs work at the new address | The saved answer of all 60 pages and the live audit's output |
| The browser check | Still the implementing session's; the endpoint test covers the same path without a browser |
| The full suite's final line | The implementing session's saved run. The reviewers were told not to run the whole suite (an emulator session was live on the machine; Round 2) and ran the Gen-17 test sets |

**Changes made between the rounds beyond the findings.**
- A mutation check of the Gen-17 tests: 787 single changes to the data, each run against the tests and against a fixed
  set of battles (figures in `PATCH_NOTES.md`). It found two gaps, both closed. No test read the scaling basis
  (workbook column Q); the row-table test now pins it for all 34 rows. And a skill row wrongly tied to one role (rally
  or garrison) changed garrison battles while only the row-table test noticed, because every behaviour test ran a
  rally; a garrison-captain test now catches it for all nine skills.
- Line coverage of the changed code was measured with the standard library, the repository having no coverage tool.
  Two changed lines that reach the network ran under no test: the scraper's fetch of one hero and the audit's page
  request. Five tests now run the scraper's fetch with the network replaced by a table of answers, and the address
  guard reads the address the audit really requests, for all 60 heroes. 127 of the 128 changed code lines now run
  under the tests; the last is the regression module's own expectation, which the regression run executes.
- The asset tests now pin the twelve images by size and SHA-1, the nine effect texts word for word, and the twelve
  blocklist hashes.
- One test for the one line of the profile loader this work changed (the note of a fallback profile names the hero's
  own generation).
- `docs/PROC_CATALOG.md`: the two chance skills (Aiden S1, Eleanor S2) had been entered in the fixed-cadence table;
  they are now in the chance table, in its columns. Found by the implementing session's own re-read, not by the gate.
- Eleanor S3 against an enemy without Marksmen: the docs said "nothing fires"; the skill still triggers on its turns and
  deals nothing. Wording corrected in `PATCH_NOTES.md`, `docs/HERO_KITS.md`, `docs/PROC_CATALOG.md` and the loader's
  comment, and the test now asserts the trigger turns.
- A fourth open reading, found by the implementing session's re-read of the older skills with the same wording, not by
  the gate: where Eleanor S3's damage lands, and at what size. Her row follows the army engine's standing form for
  damage "to enemy <class>" on an attack cadence (Wayne S2, Cara S3, Blanchette S3: an extra packet that goes past the
  front), and the repository already records that form as unmeasured and probably too small for Cara S3. It is now
  stated in `PATCH_NOTES.md` (four readings where there were three), `docs/HERO_KITS.md`, `docs/PROC_CATALOG.md`, the
  `ENGINE_REBUILD/QA_REPORT.md` banner and the loader's comment. No row changed. The comparison with Wayne S2's and
  Cara S3's rows was also made exact: three label fields are written differently, and with their values none of
  Eleanor's 156 comparison battles changes.
- `docs/HERO_KITS.md`: Bertha S3's open reading is named in her table, as Bertha S2's and Eleanor S2's are.
- `ENGINE_REBUILD/QA_REPORT.md`: a dated banner (no engine change; Dominic S2's inert row and the older class rule,
  as reworded below).
- Lint clean-up on lines this work added (spelled-out regex flags, parentheses around split strings, a dict literal, an
  unused name); no behaviour change.
- A reading of the patch notes' paragraph "How the army engine runs them" against the tests, statement by statement, by
  the implementing session: three statements had no test (Aiden's S1 and S3 on a side without Infantry; Bertha S3
  never named in the replay log; the count of Eleanor S3's triggers when its packet is empty). One test and two
  assertions now hold them. A test of Eleanor leading a side without Marksmen was added beside them, and it showed
  that her S2 still rolls there, is shown in the replay and kills nothing. That is the engine's older rule for a
  hero's chance and turn-cadence skills (`_skill_is_alive`: some of the side's troops must stand, not the hero's own
  class), the same for Viveca S2; the patch notes' list of things reported and not changed now states it in full.
  The mutation check's behaviour group was run again on the 286 changes it had missed and still misses all 286.
- `docs/PROC_CATALOG.md`: the two Bertha rows name their open readings, as the two Eleanor rows do.
- `docs/HERO_KITS.md` says what Eleanor's S2 and S3 do on a side without Marksmen, as it said for Aiden's and Bertha's
  skills; the lab engine's notes name Eleanor S3 beside the target-class bonuses its family 3 leaves out (a
  comment; no lab code changed for it).
- `.claude/skills/wos-hero-identifier/SKILL.md`: the Gen-17 row no longer says "portrait badge 17", which no screenshot
  has shown yet.
- `PATCH_NOTES.md` reports one more older oddity: the front-end rules (`UX_BACKLOG.md` section 0) say the page starts
  with a byte-order mark; it has none, at HEAD or now.
- The older rule for a side without the hero's troop class is now stated against the lab findings register
  (`ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` row 22) in `PATCH_NOTES.md`, the `ENGINE_REBUILD/QA_REPORT.md`
  banner and the loader's comment on Aiden S1. The register already holds it: a buff with no packet of its own is
  not tied to its class (measured on a turn-cadenced buff, Gordon S2), which is what the army engine does for Aiden
  S1 and S3; a skill with a damage packet of its own is neither triggered nor counted there (measured on Sonya S3
  and on Gordon S1; the row's third measured skill, Sonya S2, has no packet of its own and is tied by its strike
  counter, so corrected after Round 3), which the army engine does not apply to a chance packet, so Eleanor S2 is
  counted and shown and kills nothing, as Viveca S2 is. The banner had called the first a defect and the loader's
  comment had named Gordon S2 as a chance buff; both corrected. `docs/HERO_KITS.md`: Aiden S3's row says it goes on
  without Infantry, as his S1 row does.
- `PATCH_NOTES.md`, Bertha S2: the sentence on why the rows cannot code the word-for-word reading said that a
  damage-dealt row of 100 % or more is always a packet. That is not the engine's rule, and the sentence now says
  what the rule does with that row: written as the text states it, a friendly damage-dealt row is run as a packet
  on two counts (it lasts one turn, and its per-trigger value is 100 % or more: `_row_is_direct_damage`), and the
  one exception a row's own data can make (a damage-taken row beside it in the same skill) holds only under
  100 %. Round 2's corrections added that the function's other exceptions name heroes (Renee S2 and S3, Lynn S1).
- `PATCH_NOTES.md` and `docs/HERO_KITS.md`, Eleanor S2: three sentences said the army engine has one form for a
  damage increase lasting one turn, a packet. It has another, which Bertha S3 uses (a status, when a
  damage-taken row stands in the same skill, the row's per-trigger value, or its stored value when it has none,
  is under 100 % and it is not on the Skills channel; until Round 5 this record said "the row's stored and
  per-trigger values are both under 100 %", Round 5 finding 2), and it names heroes whose rows are never
  packets (Renee S2 and S3, Lynn S1). The sentences then said "with no damage-taken row beside it", as the
  loader's comment already did; the corrections after Round 2 rewrote them and named the heroes (see Round 2,
  finding 2).
- `PATCH_NOTES.md`, `docs/HERO_KITS.md` and the loader's comment, Bertha S3: all three called Ahmose S3's row
  "the one working army-engine row" of the game template that Ahmose S3, Dominic S2 and Rufus S2 share. Rufus S2's
  row works too, as an Attack row; Dominic S2's is never applied. They now say what the patch notes' paragraph on
  the open readings already said: Ahmose S3's is the one row of the template that works as a damage-dealt
  increase. Comment lines only in the loader.

---

## Round 2 (2026-12-12): FAIL

Two fresh reviewers of the same kind (`qa-gate`; neither wrote the change, neither saw Round 1's conversation) reviewed
the tree at the same time, each with half of the criteria, because one reviewer's working budget did not cover all six
in Round 1. Both had to report PASS.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | FAIL: three blocking findings (one blocking until cleared), two notes |
| B | D image capture, E front-end, F nothing else broken or weakened | FAIL: one blocking finding and two notes on this change; two notes confirming older defects the patch notes report |

**What they found right.** Reviewer A: the capture is faithful; all 34 rows and the stat block hold field by field
against the wiki at level 5; seven pairs of rows are identical to the older rows they follow (Aiden S1 and Gisela S2,
Aiden S2 and Estrella S2, Bertha S1 and Hank S1, Eleanor S1 and Estrella S1, and the three widgets); every number the
patch notes quote is right; no engine code changed. Reviewer B: the twelve images are the right pictures, intact, and in
the blocklist (the asset test reads each file's size and SHA-1, and the portraits' manifest figures match; no icon
manifest exists); the front-end is complete and the endpoint test passes; no production-engine file changed; the 70 new
tests are there and no test was deleted, skipped or weakened; every gate figure it could check against a saved output
matches, and the back-test output is identical to HEAD's.

| # | Reviewer | Kind | Finding | What was done |
|---|---|---|---|---|
| 1 | A | Blocking (C) | `PATCH_NOTES.md`, Eleanor S3: a third reading (a lift that counts only when the struck class is Marksmen) "has no form in the army engine". A foe-side damage-taken row aimed at one enemy class through its receiver is a status while it lasts whole turns, and the repository has one: Ahmose S3's second row, on enemy Infantry. | The bullet now says the reading has no exact form a row can take, names that nearest form, says how it differs (it lifts every hit the enemy Marksmen take while it is up, from Eleanor's Infantry and Lancers and from skill packets too, and it puts on the enemy a damage-taken status the text does not name), and says it was not chosen for that reason. No row changed. |
| 2 | A | Blocking (C) | The Eleanor S2 choice cited one clause of the owner rule of 2026-10-01 (a per-attack chance of more damage is a direct-damage proc, as Molly S2's) and left out the clause beside it: per-attack skills whose text gives a duration last as written. Eleanor's second clause gives one turn. Gordon S2, the example given for the one-turn rule, is a packet on a second count too (its 150 %). | Both clauses are now given, with why the second was not applied: its examples last two turns, and this skill's rows cannot hold a one-turn status, because the army engine runs a friendly damage-dealt increase lasting one turn as a packet except in two cases that do not apply here (a damage-taken row in the same skill with further conditions; a hero the engine names). So written in `PATCH_NOTES.md` (bullet and table row), the loader's comment, `docs/HERO_KITS.md` and `docs/PROC_CATALOG.md`, and before Round 3 in the lab engine's note. Hendrik S3 is the example of the one-turn count alone; Gordon S2 is named as a packet on two counts. The reading stays OPEN. |
| 3 | A | Blocking until cleared (B, C) | The loader's comment said "Hendrik S3 is this row's shape at the same 0.40"; the reviewer's shell refused the script that prints Hendrik S3's stored row. | Cleared by the stored row, now saved (`rows_by_rule_out.txt`): Friend, Marksman, Damage Dealt, channel Both, 0.40 a trigger, lasting one turn. It has 11 of its 16 fields as Eleanor's second row has them; the five others say how it triggers (every 3 turns, against a 50 % roll on each Marksman attack) and the stored average that follows. The comment and the patch notes now name what is shared: "this row's side, class, channel, 0.40 and one-turn duration". |
| 4 | A | Note (C) | Aiden S1 reads "troops' Defense" where Gisela S2, whose rows it follows, reads "all Troops' Defense". | The loader's comment names the difference: the catalog stores "troops'" without "all" on all three classes (Elif S2, Wu Ming S3), and Aiden S2's rows do the same. |
| 5 | A | Note | The `ENGINE_REBUILD/QA_REPORT.md` banner shortened the lab register's row 22: its measured clause names a turn-cadenced buff (Gordon S2); for the chance buffs (Gisela S2, Aiden S1) the reading that they are not tied to their class is the lab engine's. | The banner now says so: MEASURED on Gordon S2, and so Aiden S3; the lab engine reads a chance buff the same way (Gisela S2, and so Aiden S1), though the reports measured only the turn-cadenced case. |
| 6 | B | Blocking (documentation) | `docs/GEN16_AUDIT.md` row J13 says the source audit anchors on the live page through `_TITLE_ALIASES`, which this change removed. | A dated note in J13 says the table is gone and how `--live` reads the pages now; `CONTEXT_INDEX.md` lists it as stale trap 16. |
| 7 | B | Note | The endpoint test checked the nine effect texts for presence only. | It now compares them with the display cache word for word. With one space added to Eleanor S2's text in memory it fails (`r2/mut_effect_text_out.txt`). |
| 8 | B | Note (cosmetic) | One blank line, not two, before a class in `test_fetch_hero_skill_assets.py`. | Two now. |
| 9 | B | Older defect, reported | The profile loader writes absolute paths into the tracked avatar manifest; the reviewers' own runs had rewritten it (33 lines added, 6 removed). | Not changed (reported in `PATCH_NOTES.md`). The implementing session puts the file back after every Python run: 27 lines added and none removed against HEAD, the three new heroes' entries. |

Reviewer B also found three other older items the patch notes report to be true: the page has no byte-order mark
although `UX_BACKLOG.md` section 0 says it has one; that section's self-check finds nothing; 57 older cached lines
keep "% .".

**What the reviewers said they could not verify in Round 2, and what Round 3 is given for it.**

| Could not verify | Given in Round 3 |
|---|---|
| The implementing session's whole-suite, back-test, regression and audit runs, the mutation passes and its other check scripts (both reviewers: the shell refuses those modules, and in Round 2 two of the three scripts tried) | The same saved outputs, to be judged as documents with the scripts beside them; the light runs on the final tree, which the reviewers can repeat |
| That the code changed after the gate run is comment lines only (`post_gate_changes.py`, refused) | Its output, saved again after the last edit: the loader's five comment blocks, the audit's one, and the lab engine's one string |
| Hendrik S3's and Gordon S2's stored rows, and Molly S2's (A) | `rows_by_rule_out.txt`: every field of those rows and of the rows the Eleanor and Bertha passages compare, with how the engine classes each |
| The second site's Gen-16 figure of 833 % (A) | That page, saved (`wosheroes16/gen16.html`) |
| The garrison behind the battle report the Eleanor S3 bullet cites (A) | The report itself, in the repository (`wos_sim/data/reports/report_007.json`): a garrison of Infantry and Lancers, about 71 % and 29 % |
| The scraper paragraph's counts and its comparison with Ursar's cached record (B) | `r2/scraper_claims_out.txt`. It found two statements wrong; both were corrected before Round 3 (below) |
| The Gen-16 images' dimensions (B) | `r3/png_dims_out.txt`: every Gen-16 and Gen-17 portrait 350 × 350, every icon 128 × 128 |
| The battle lengths quoted in the patch notes' Tests paragraph (B) | `mut/long_lengths_out.txt` |
| The lab wording-family tests (B: its budget) | Part of the light runs; the reviewers can run them |
| The control-character scan (B) | Part of the light runs (`light_r3/summary.txt`) |
| The browser checks (B) | Still the implementing session's; the endpoint test covers the same path without a browser |

**Changes made between Round 2 and Round 3 beyond the findings.** The implementing session checked against saved
pages and outputs the statements the reviewers could not verify, and re-read the passages the findings touched.
- Scraper paragraph of `PATCH_NOTES.md`: it counted 338 skill texts; the 60 pages hold 172 expedition skills, so 344
  texts (a name and an effect text each), and the 71 that the new clean-up changes are all effect texts. It said
  Ursar's cached record was identical, spaced level ladders included: the names are identical and the icons are the
  same files byte for byte, but the page now links them on another host, the cached Skill 1 text keeps a space before
  its full stop, and only the three Gen-17 pages write spaced ladders (the other 57 write them tight). Corrected.
- Cross-check paragraph: it said the second site's value labels match the rows each skill was modelled on. Two do not.
  Aiden S3 shows "Attack Up", the stat of his own rows, where Hendrik S2, whose form they follow, shows "Defense Up";
  Eleanor S3 shows a bare "Values" where Wayne S2 and Cara S3 show "Extra Damage to Lancers Up" and "Extra Damage to
  Marksmen Up". The paragraph now gives the labels pair by pair, from the older generations' pages of the same site,
  saved 2026-12-12 (`r3/wosheroes_labels_out.txt`).
- The patch notes' audit paragraph and one comment of `wos_sim/skill_source_audit.py` named the 2026-12 pages as the
  spaced-ladder form; they now name the three Gen-17 pages.
- `docs/HERO_KITS.md` said Dominic S2 "carries the same words" as Bertha S3; it now says what the two share (the same
  two figures, and the same labels on the second site).
- The lab engine's note on Eleanor S2 (`WORDING_LEFT`, a string in research code) now carries the owner rule's clause
  on texts that give a duration, as the other four places do (finding 2).
- The Eleanor S2 passages state the engine's exception: a friendly damage-dealt increase lasting one turn is a
  status when a damage-taken row stands in the same skill, the row's per-trigger value (its stored value when it
  has none) is under 100 % and it is not on the Skills channel, or when the engine names the hero (Renee S2 and S3,
  Lynn S1). Until Round 5 they said "the row's stored and per-trigger values are both under 100 %" (Round 5,
  finding 2). Four
  sentences that said a row cannot hold a one-turn status now say this skill's rows cannot, and the patch notes quote
  Hendrik S3's and Gwen S3's texts each where they gave one quote for both.
- `CONTEXT_INDEX.md`: its "Last audited" line gave 2026-12-12 for rows added from 2026-12-09, and its row for this
  record read 2026-12-10; both corrected. The patch notes' Docs paragraph now names `docs/GEN16_AUDIT.md`.
- This record: two Round-1 bullets on the engine's packet rule made exact; the gate's limits say what its shell
  refused in Round 2.
- The patch notes' Gates paragraph lists all three rounds of corrections.

---

## Round 3 (2026-12-12): FAIL

Two fresh reviewers of the same kind, neither of them a reviewer of an earlier round, each with half of the criteria as
in Round 2. Both had to report PASS. Each judged the implementing session's saved outputs as documents, with the
scripts beside them, and repeated the light runs.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | FAIL: two blocking findings, both on wording (A and B hold); two notes |
| B | D image capture, E front-end, F nothing else broken or weakened | FAIL: two blocking findings, both on wording; three notes; two older items confirmed |

**What they found right.** Reviewer A: all 34 rows, the averages and the stat block hold against the wiki at level 5;
the seven pairs said to be identical field for field are, and the other rows differ from the rows they follow exactly as
the comments say; the engine does what the documents say for all nine skills and three widgets (packet sizes 0.1875,
0.15, 0.06 and 0.09, the first triggers, the paths for a side without the class); the 22 Gen-17 engine tests run the
real engine and can fail; the statement of when a one-turn damage increase is a status is exact wherever it is made
(Round 5 found that it was not: finding 2), and both clauses of the owner rule stand in all six Eleanor S2 places;
Eleanor S3's "no exact form a row can take" holds; every record, number and label pair it checked is quoted truly; this
record's account of Round 2's Reviewer A is true. Reviewer B: the twelve images are the right pictures at the Gen-16
sizes, numbered as the wiki's pages number them, pinned by SHA-1 and in the blocklist, the portraits' manifest figures
matching; the page changes four lines and keeps one hero list; the endpoint test runs the real app and can fail; no
engine file changed; the 70 new tests are there, none skipped or weakened, and no configuration changed; every mutation,
coverage and scraper figure equals its log; the documents it checked are true; this record's accounts of Round 1 and of
Round 2's Reviewer B are true; line endings and byte-order marks are as the repository's other files have them.

| # | Reviewer | Kind | Finding | What was done |
|---|---|---|---|---|
| 1 | A | Blocking (C) | `PATCH_NOTES.md`, Bertha S2: "coded as the game's other every-Nth-attack bonuses are". Sonya S2's "Lancers deal 15..75 % more damage every 2 attacks", the skill the change cites for Bertha S2's other clause, is stored as a Lancer Attack proxy row, and the lab engine reads it as a lift of the normal attack credited to that attack (ASSUMED): the word-for-word reading the documents call OPEN for Bertha S2. No Bertha S2 passage said so. | A census of the 172 saved skill texts (`r4/every_nth_out.txt`: 19 skills give an effect every N attacks or strikes, Bertha S2 among them; Ahmose S1's "once every four times", which its patterns miss, makes a twentieth: Round 6, changes beyond the findings) showed that the general claim did not hold. Of the older skills that add damage to their own troops' attack on such a count, Sonya S2's alone is not run as a packet: it is held as Attack rows. Cara S3's, Fred S3's, Gordon S1's, Gwen S2's and S3's, Ligeia S2's and S3's, Ursar S3's, Vulcanus S2's, Wayne S2's and Xura S2's are packets, and so are Blanchette S3's: stored as damage-taken rows on the enemy Lancers and Marksmen lasting one attack, which the army engine turns into packets aimed at those classes (corrected after Round 4; `r5/every_nth_out.txt`). Eleonora S3, Hank S2 and Nora S3 raise all troops' damage dealt for longer than the attack, and Lynn S3 raises Attack; those four are statuses. Ligeia S3's "increasing Marksmen's damage by 20..100 % against the target every 2 attacks", worded like Bertha's, is read by the lab engine as Sonya S2's is (the army engine runs it as a packet). The bullet now says the skill is coded as Ursar S3's text is, gives the lab engine's reading of Ligeia S3 and Sonya S2 and how the army engine holds each (Sonya S2's as one of the proxy rows the owner kept at face value), and says that a damage-dealt row written as the text states it cannot code the word-for-word reading. `docs/HERO_KITS.md` (Bertha S2's row) says the same in short. The loader's comments on Bertha S2 and S3 now mark both readings UNMEASURED and OPEN, as the comments on Eleanor's do. No row changed. |
| 2 | A | Blocking (documentation) | `PATCH_NOTES.md` (the class-rule bullet) and this record said row 22 measured "a skill with a damage packet of its own" on Sonya S2 and S3 and on Gordon S1. Sonya S2 has no packet of its own in either engine; the row ties it to its class through its strike counter. | Both now say: measured on Sonya S3 (a packet every 5 turns) and on Gordon S1 (a packet every 2 attacks); the row's third measured skill, Sonya S2, has no packet of its own and is tied by its strike counter. The `ENGINE_REBUILD/QA_REPORT.md` banner and the loader's comment did not carry the error. |
| 3 | B | Blocking (documentation, F) | `PATCH_NOTES.md`, audit paragraph: "the saved-text report is the same line for line before and after these changes". HEAD's audit code cannot read Bertha S2's and Eleanor S3's cadence wordings, so the two reports cannot be equal; the saved pair of reports behind the sentence was made by code that already read them. | HEAD's audit code was run on the same saved text (`r4/head_audit/`): 163 checks, 17 non-ok. Its report equals the changed audit's line for line except Bertha S2's and Eleanor S3's rows, which it marks a mismatch ("Workbook tokens not found in wiki text: every 2 attacks"). The paragraph now says so, and that the change to ladder counting alters no line. |
| 4 | B | Blocking (documentation, F) | `PATCH_NOTES.md`, Gates paragraph: with its old note string put back, `heroes.py` was said to have "the same syntax tree"; the check shows the same tree shape with that string different. The check undoes the listed edits and compares; it shows what the listed edits are, not that no other edit was made after the gate run. | The paragraph now says what the check shows. A second check was added: with every listed edit undone, each of the three code files has as many lines added or changed against HEAD as the gate run's coverage script found (223, 46 and 22 lines, of which 68, 28 and 5 carry code; `post_gate_changes_out.txt`). |
| 5 | B | Note (older text in a bullet this change edited) | `TOOLS.md`, the recipe's regression step: its anchors check "already FAILS at HEAD". The check has been report only since 2026-10-18, and the run ends ALL GREEN. | Corrected. |
| 6 | B | Note (the reviewer listed it with the defects that predate the change; the figures it names were written by this change, in place of HEAD's "currently 18/145 mismatches") | `TOOLS.md`, the audit's line quotes 163 checks and 15 non-ok beside "regenerates `ENGINE_REBUILD/SKILL_SOURCE_AUDIT.md`", whose tracked copy was not regenerated. | The line now says the tracked copy is a live run committed on 2026-07-07 before the Gen-17 heroes, with 18 mismatches in 145 checks, and that the new figures come from a run to a scratch file. |
| 7 | B | Note | The reviewers' own runs may have rewritten the avatar manifest. | Put back after the round: 27 lines added, none removed. |

Reviewer A's two other notes: Sonya S2's damage half has been an Attack proxy since before this change (`GAME_RULES.md`
and the lab engine's proxy list record it), which matters here only for finding 1; and the precedent the loader's
comment names for Aiden S1's "troops'" holds (Elif S2's and Wu Ming S3's rows). Reviewer B confirmed two older items
the patch notes report: the page has no byte-order mark although `UX_BACKLOG.md` section 0 says it has one, and that
section's self-check finds nothing.

**What the reviewers said they could not verify in Round 3.** Both: the implementing session's runs (the whole suite,
the back-test, the regression, the audit, the Node suite, ruff, the mutation and coverage passes, and its helper
scripts), which their shells refuse; they judged the saved outputs as documents and found them whole and in agreement
with the code and with their own runs. Neither ran the whole suite, the back-test or the regression on the final tree
(held, below). Each judged the evidence on the final tree enough for its criteria: Reviewer A because since the gate
run the code changes are comments and one string and its two test selections pass; Reviewer B because of its light
runs, the changed-line counts and edits confined to comments, one string and test files. Reviewer A: the exact counts
996 and 1,231 of 2,400 and 27 triggers in 60 turns come only from the implementing session's outputs (the tests pin
rate bands); it did not read `r3/wosheroes_labels.py` (it checked the Gen-17 labels against the saved page; the older
heroes' labels rest on the script's output); it used the saved visible text of the three wiki pages, not their HTML.
Reviewer B: with no network it could not compare the twelve images with the wiki's files (their identity rests on the
pinned SHA-1s, the saved pages' icon numbering and its look at each picture); it did not reproduce the browser checks,
the perceptual-hash algorithm beyond the test's recomputation, or the emulator timings. Round 4 is given the same, with
the outputs of this round's checks.

**Changes made between Round 3 and Round 4 beyond the findings.**
- The patch notes' Gates paragraph lists the fourth round of corrections.
- The implementing session ran its twelve helper scripts again on the final tree; every output is identical byte for
  byte to the one saved before Round 3. It ran this round's checks twice (the census and HEAD's audit and the changed
  audit on the saved text); each second output is identical to the first (`r4/rerun_log.txt`).

---

## Round 4 (2026-12-12): FAIL

Two fresh reviewers of the same kind, neither of them a reviewer of an earlier round, each with half of the criteria as
in Rounds 2 and 3. Both had to report PASS. Each judged the implementing session's saved outputs as documents, with
the scripts beside them, and repeated the light runs.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | FAIL: three blocking findings, all on wording (A and B hold); two notes |
| B | D image capture, E front-end, F nothing else broken or weakened | FAIL: one blocking finding, on wording; four notes |

**What they found right.** Reviewer A: the classes, the generation, the rarity, the gear names and the nine names and
effect texts with their ladders match the wiki's text character for character, and the key figures match the saved
pages' HTML; the stat block (23.0184 / 5.75, each 1.0798 times Gen-16's) holds, and the second site agrees; all 34 rows
and their averages hold at level 5, the seven pairs said to be identical field for field are, and every other difference
from the row followed is as described; the engine does what the documents say (Bertha S3 a status through the
damage-taken pairing, Eleanor S2's second row a packet on the one-turn count, Hendrik S3's row sharing 11 of its 16
fields with it, Dominic S2's row inert, `K_skill` marked still fitted, `specific_target` read only by the packet
builder); the run outputs support every sentence of "How the army engine runs them"; the 22 Gen-17 engine tests run the
real engine, can fail and pin every documented behaviour; for the four open readings no more faithful encoding exists
without an engine change, and there is no fifth open reading; the older texts and records the documents cite exist as
quoted; this record's account of Round 3's Reviewer A is true. Reviewer B: the twelve images are the right pictures at
the pinned sizes and SHA-1s and are in the blocklist, and the portraits are registered in both avatar manifests; the
page changes four lines and keeps one hero list; the data scripts add the three heroes and nothing else; the endpoint
test runs the real engine and can fail; no engine file changed; the 70 new tests are there, no line of a test file was
removed, none is skipped or weakened, and no configuration changed; the back-test output equals HEAD's, and the suite,
regression and audit figures hold; the copy of HEAD's audit code matches HEAD's file in size and in its difference from
the changed file; the post-gate check and its counts hold; the mutation and scraper figures equal their logs; the
documents it checked are true but for its finding; this record's accounts of Rounds 2 and 3 in its part are true; line
endings, byte-order marks and a scan for secrets are clean.

| # | Reviewer | Kind | Finding | What was done |
|---|---|---|---|---|
| 1 | A | Blocking (documentation) | This record, Round 3 finding 1 ("what was done"): "Blanchette S3's is held as damage-taken statuses". Its two rows (enemy Lancers +40 % and enemy Marksmen +20 % damage taken, every 2 strikes, lasting one attack) run as packets aimed at those classes: a foe damage-taken row that lasts attacks or strikes makes the skill a damage skill (`pvp_turn_engine._is_next_attack_dt_row`, `_is_damage_bearing_rows`), and in a skill with no damage row the packet builder turns it into packets (`_skill_packets`); as a status it could never act (`_row_active_for_effect`). On a trigger turn the kills credited to Blanchette S3 equal those of the two packets (`target_class_check_out.txt`). The census behind the sentence (`r4/every_nth.py`) judged a row by `_row_is_direct_damage_for_skill` alone, and so also printed Gwen S2's and Vulcanus S2's rows of that kind as statuses. `PATCH_NOTES.md` was right ("is stored otherwise and runs the same"). | The census now follows the engine's routing (`r5/every_nth.py`, output `r5/every_nth_out.txt`; six verdicts differ from Round 4's output and no other line): Blanchette S3's two rows are packets aimed at the enemy Lancers and Marksmen, and Gwen S2's three rows of that kind and Vulcanus S2's one lift their own skill's packets. Round 3's row now puts Blanchette S3 with the packets: Sonya S2's Attack rows are the one older skill of the kind not run as a packet. |
| 2 | A | Blocking (C, documentation) | `PATCH_NOTES.md`, Skills paragraph: "each in the form of an existing row with the same wording"; the loader's header comment: "Every row mirrors an existing, engine-exercised encoding of the same wording". By the change's own notes the older skill's words differ for Bertha S2 (Ursar S3's), Bertha S3 (Ahmose S3's), Eleanor S2's +40 % (no older row has its words with its duration) and Eleanor S3 (Wayne S2's and Cara S3's): the over-general claim Round 3 removed from Bertha S2's bullet. | Both now say that each row follows an existing row the engine already runs, named in the table (in the loader, in its comment), that the older skill's words are not always the new text's, and that four readings are OPEN. |
| 3 | A | Blocking (documentation) | The loader's comment and `docs/HERO_KITS.md`, Bertha S3: "a target's damage-taken increase multiplies bursts too (MEASURED, Mia S1 M06 / M07, GAME_RULES s.6v)". Section 6v labels the M06 / M07 bullet SUPPORTED and leaves the 9 October readings flagged, not fitted; it states the fact as MEASURED on Gwen S1's target damage-taken bonus (G02 / G03). | Both now cite "MEASURED on Gwen S1's (G02 / G03, section 6v)". The engine's own older comment above `_is_per_attack_effect` (`pvp_turn_engine.py`) cites 8A and M06 / M07 for Mia S1's curse reaching the bursts; it predates this change and was not changed (the lab register's row 7 marks the curse's form MEASURED and its cross-class coverage SUPPORTED for two classes). |
| 4 | B | Blocking (documentation; D and F) | `PATCH_NOTES.md`, assets paragraph, and this record, Round 1 finding 7: after the capture of 2026-12-10 "the twelve images came back byte for byte the same". Only the three portraits were downloaded that day: the scraper keeps a skill icon that is already on disk (`scripts/fetch_hero_skill_assets.py`, as at HEAD), and the nine icon files were last written on 2026-12-09 at 22:10. | The implementing session downloaded all twelve again on 2026-12-12 at 22:18, the owner's time, from the addresses in the avatar manifest and the display cache, each found in the hero's saved wiki page: all twelve equal the files byte for byte, and the portraits match the manifest's SHA-1s and sizes (`r4/refetch_images.py`, output `r4/refetch_images_out.txt`, downloads in `r4/refetch/`). Both places now say that the portraits were downloaded again on 2026-12-10, that the icons were not, and that all twelve were on 2026-12-12 and matched. |
| 5 | A | Note | The loader's header calls the quoted effect texts "wiki-verbatim"; they have straight apostrophes where the page has curly ones, and Aiden's widget quote left out the "Guardians of Iron : " the page puts before it. | The header now says the quotes are the wiki's words and figures with straight apostrophes; Aiden's widget quote has the page's whole line. |
| 6 | A | Note (older) | This record, Round 1 item 10, names one halved average of Ahmose S3; its damage-taken row stores one too (0.125 against 0.25). | Item 10 now names both; the engine reads the per-trigger value of each (`_row_amount`). |
| 7 | B | Note (older, outside the prototype) | The production shell's generation badges (`shell/assets_prod/manifest.json`) stop at `gen.14`; generations 15 to 17 have none. | Added to the patch notes' list of things found and not changed. |
| 8 | B | Note | The evidence index gave the light runs and the helpers' re-runs as 13:43 to 13:44 UTC; the files say 13:59:08 to 14:00:18 UTC. The brief listed `git hash-object` as allowed; the reviewer's shell refused it. | The Round 5 index takes each time from its file; the Round 5 brief does not list `git hash-object`. |
| 9 | B | Note | The reviewers' runs rewrote the avatar manifest. | Put back after the round: 27 lines added, none removed. |

Reviewer B also confirmed three older items the patch notes report: the page has no byte-order mark although
`UX_BACKLOG.md` section 0 says it has one; that section's self-check finds nothing; 57 lines of older cached texts keep
the stray space, and exactly three texts lost it. On the size of the change Round 4's Reviewer B agrees with those of
Rounds 2 and 3: one commit, as the Gen-16 heroes were added (ed92484), or, if the owner wants it split, (1) the engine
data and its tests, (2) the scraper, assets, manifests and blocklist, (3) the audit, (4) the front-end and the endpoint
test, (5) the documents.

**What the reviewers said they could not verify in Round 4.** Both: the implementing session's runs (the whole suite,
the back-test, the regression, the audit, the Node suite, ruff, the mutation, oracle and coverage passes, and its
helper scripts), which their shells refuse; they judged the saved outputs as documents and found them in agreement
with the code and with their own runs, except the census's verdict column (finding 1). Reviewer A: the exact counts
996 and 1,231 of 2,400 and 27 come only from those outputs (the tests pin rate bands); it read the saved pages' HTML
for the key figures and phrases only and the saved text for the full texts, and it did not confirm Bertha's widget
sentence in the HTML ("an apostrophe-encoding miss in my search": the page writes that apostrophe as `&#39;`), though
the saved text and the second site agree. Reviewer B: with no
network it could not compare the images with the wiki's files (the implementing session did so after the round:
finding 4); it did not reproduce the browser checks, the perceptual-hash algorithm beyond the test's recomputation or
the emulator timings, did not re-read Round 1's report or the blank-line edit of `test_fetch_hero_skill_assets.py`,
and did not run the `-k "Gen17 or gen17"` selection itself.
Both judged the evidence on the final tree enough for their criteria, with the whole suite, the back-test and the
regression still to be run before the commit. Round 5 is given the same, with the outputs of this round's checks.

**Changes made between Round 4 and Round 5 beyond the findings.**
- The patch notes' Gates paragraph lists the fifth round of corrections.
- The post-gate check (`post_gate_changes.py`) puts back ten blocks of the loader's comment lines, this round's three
  first; with all of them put back the counts still equal the gate run's.
- The implementing session ran its twelve helper scripts, the corrected census and the two audits again on the final
  tree; every output is identical byte for byte to its saved copy (`r5/rerun_log.txt`).

---

## Round 5 (2026-12-12): FAIL

Two fresh reviewers of the same kind, neither of them a reviewer of an earlier round, each with half of the criteria as
in Rounds 2 to 4. Both had to report PASS. Each judged the implementing session's saved outputs as documents, with
the scripts beside them, and repeated light runs.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | FAIL: three blocking findings, all on wording (A and B hold); four notes, one on an older defect |
| B | D image capture, E front-end, F nothing else broken or weakened | FAIL: two blocking findings, both on wording; three notes, one confirming an older item |

**What they found right.** Reviewer A: the classes, the generation, the rarity, the gear names and the gear skills at 15
%, the nine names and effect texts with their ladders (the display cache keeps the curly apostrophes) and the icon
numbers match the saved wiki text character for character, and the raw pages hold the stat figures and all three widget
sentences; the stat block (23.0184 / 5.75, each 1.0798 times Gen-16's) comes from the wiki's figures as Gen-15's and
Gen-16's did, and the second site gives the same 2,301.84 %; all nine supplemental heroes are in `hero_generations.json`
and their profiles are made before the fallback loop, so no profile carries the fallback note; all 34 rows hold at level
5 in every field and average, the seven pairs said to be identical field for field are, and the other rows differ from
the rows they follow only as described; the engine's routing functions do what the documents say, finding 2 apart;
`K_skill` is marked still fitted; the 22 Gen-17 engine tests run the real build and simulation, can fail and pin every
sentence of "How the army engine runs them" (the exact counts 996, 1,231 and 27 only as rate bands); the four open
readings are marked OPEN everywhere and their figures recompute; every source the documents cite says what they say,
every label pair of the cross-check matches the second site's saved pages and every older quote matches the saved cache;
it found no fifth open reading and no more faithful encoding that would not need an engine change; this record's "what
was done" for Round 4's findings 1 to 6 is true in the tree. Reviewer B: the twelve images are the right pictures at the
sizes of the earlier generations, and the icons are the Expedition panel's (numbers 4 to 6); each of the twelve
downloads of 2026-12-12 equals the repository's file byte for byte, by its own comparison, and a pair of different files
fails the same comparison; the two avatar manifests carry the portraits' sizes and SHA-1s, and the asset test hashes the
real files; the blocklist grows from 367 to 379 entries and its two re-labels are explained; the page changes four lines
and has no other hero list or generation cap; the data scripts and the display cache add the three heroes and nothing
else; the endpoint test runs the real application and engine and can fail; no engine file changed; the changed test
files only add lines, the 70 new tests are there, nothing is skipped or weakened and no configuration changed; the
back-test output equals HEAD's; the figures given for the suite, the regression, the Node suite, ruff, the mutation and
coverage passes and the scraper equal their outputs; the copy of HEAD's audit code gives the same hunks against the
changed file as `git diff HEAD`; the post-gate check is sound; no test opens a changed document; the documents it
checked, among them the patch notes' Assets, Front-end, Scraper, Audit, Gates and Docs paragraphs, are true, findings 4
and 5 apart; this record's account of Round 4's Reviewer B is true but for finding 9 below, and its Round 5 section
held, light-run figures included; the evidence index's times match the files; line endings, a scan for secrets and `git
status` are clean.

| # | Reviewer | Kind | Finding | What was done |
|---|---|---|---|---|
| 1 | A | Blocking (documentation) | This record, Round 4 ("What the reviewers said they could not verify"): Reviewer A's search of the HTML "missed Bertha's widget sentence (the page's curly apostrophe)". The page writes that apostrophe as `&#39;`, a straight one; the report said "an apostrophe-encoding miss in my search". | The sentence now gives the report's words and says how the page writes the apostrophe. |
| 2 | A | Blocking (C, documentation) | Five places said that the army engine's exception (a friendly damage-dealt increase lasting one turn run as a status) needs "the row's stored and per-trigger values" both under 100 %: `PATCH_NOTES.md`'s Eleanor S2 bullet and its Gates paragraph's account of the third round, the loader's comment on Eleanor S2, and this record (in the changes made after Round 1 and in those made after Round 2). `_row_is_direct_damage_for_skill` compares the row's `_row_amount` and its per-trigger value with 1.0, and `_row_amount` returns the per-trigger value whenever one is stored, taking only its sign from the stored value; the stored average of such a row is never read. No Gen-17 row changes: Bertha S3 stores 0.60 both ways, and Eleanor S2's skill has no damage-taken row. This record's Round 3 section reports the statement as exact wherever it is made. | All five now say "the row's per-trigger value (its stored value when it has none) is under 100 %"; the Round 3 section's sentence now points to this finding. |
| 3 | A | Blocking (documentation) | `PATCH_NOTES.md`, Eleanor S3: "Blanchette S3 carries the same words". Its damage clause and figures are Cara S3's, but it ends on "every 2 strikes" where Cara's says "every two attacks", and the count is the subject of the bullet. "Stored otherwise and runs the same" holds. | The bullet now says that Blanchette S3 carries Cara S3's damage clause and figures, with "every 2 strikes" where Cara's says "every two attacks", and runs the same: packets aimed at the enemy Lancers and Marksmen on the same turns (2, 4, 6, ...: `target_class_check_out.txt`). |
| 4 | B | Blocking (documentation, F) | `PATCH_NOTES.md`, Tests paragraph: of the 19 tests of `test_fetch_hero_skill_assets.py`, "Fourteen on inline HTML" and "Five run the fetch". Four of the fourteen use no HTML (the module's `main`, `BASE_URL`, the page address, Nora's slug), and the fifth of the five reads a fresh cache's heading without a fetch. | The paragraph now gives four tests on the module itself, ten on inline HTML, four that run the fetch and one on a fresh cache's heading. |
| 5 | B | Blocking (documentation, F) | `CONTEXT_INDEX.md`, the row for this record: read cost "short". The record was 54 KB; in the index "short" goes with entries of 4.5 to 16 KB, "medium" with 7.6 to 30 KB and "long" with about 110 KB. The reviewer proposed "54 KB, medium". | The row now reads "about 70 KB, large": the record was 68 KB with Round 5's entry and grows with each round (after Round 6 the row reads "over 70 KB, large": Round 6, note 5), and the index calls its entries of 44 and 58 KB "large" (its lines 57 and 58), which the reviewer's account of the scale left out. "Read the latest Round section first" stands beside it as before. Older rows of the index give other sizes than their files have now (`PATCH_NOTES.md` "short", over 200 KB; `GAME_RULES.md` "58 KB", 155 KB; `docs/GEN16_QA_GATE.md` "~110 KB", 146 KB); they were not changed. |
| 6 | A | Note | The loader's header says that the quoted effect texts are the wiki's words. It reads as covering the Gen-17 texts, which are exact, but the comments also quote older skills with their ladders shortened, and one quoted string, the template named in Bertha S3's comment, is no skill's text. | The header now names the Gen-17 texts and says that quotes of older skills may shorten their ladders; the template is written without quotation marks. |
| 7 | A | Note (C) | The Bertha S3 bullet of the four open readings names the template's two other encodings but not what they would change; the Bertha S2 bullet does not say why its damage clause was not coded in Sonya S2's Attack-proxy form (the reviewer judged the packet the more defensible: the owner's decision of 2026-10-02 kept the existing proxy rows and did not ask for new ones). | Bertha S3's bullet now says that coded as Dominic S2's row is, lasting one attack, the +60 % would never act, and coded as Rufus S2's it would be a +60 % Lancer Attack in the skill pile in place of a +60 % in the damage-dealt pile (`template_rows_out.txt`; `pvp_turn_engine._apply_row_to_mods`). Bertha S2's says that the decision is about the rows the catalog already held and does not ask for new proxy rows, and that Sonya S2's is the one older text of its kind not run as a packet (too broad: Round 6, finding 1), so her damage clause takes Ursar S3's packet form; her Marksmen's +30 % Attack for 1 turn is written as Sonya S2's Attack rows are, as before. |
| 8 | A | Note (older) | `lab_engine/heroes.py`, `RETAGGED_BOTH`: Dominic S1's row is read on both channels "by wording (untested on a Kills row)", with a deciding test; `GAME_RULES.md` section 6v records M03 and the lab register's row 4 marks the damage-dealt pile MEASURED. The change's citation of M03 is right; the research note is stale. | Added to the patch notes' list of things found and not changed. |
| 9 | B | Note | This record, Round 4: the list of what Reviewer B did not re-read left out the blank-line edit of `test_fetch_hero_skill_assets.py`. | Added. |
| 10 | A, B | Note | The reviewers' runs rewrote the avatar manifest (33 lines added, 6 removed). | Put back after the round: 27 lines added, none removed. |

Reviewer B also confirmed one older item the patch notes report: the page has no byte-order mark although
`UX_BACKLOG.md` (line 17) says it has one, and the page and both data scripts hold no double-encoded character. On the
size of the change it agrees with the Reviewer B of Rounds 2 to 4: one commit, as the Gen-16 heroes were added
(ed92484), or, if the owner wants it split, (1) the engine data with its tests and the regression module's expectation,
(2) the scraper, assets, manifests and blocklist, (3) the audit, (4) the front-end and the endpoint test, (5) the
documents.

**What the reviewers said they could not verify in Round 5.** Both: the implementing session's runs (the whole suite,
the back-test, the regression, the audits, the Node suite, ruff, the mutation, oracle and coverage passes, and its
helper scripts), which their shells refuse; they judged the saved outputs as documents (Reviewer A found them in
agreement with the code and its own runs; Reviewer B read the scripts it relied on). Reviewer A: it did not read the
helper scripts' source; the counts 996, 1,231 and 27 come only from those outputs; it did not check the friendly
troops of `report_007.json` ("Infantry and Lancers": the report's notes give Infantry 70.71 % and Lancers 29.28 %, no
Marksmen, which the implementing session read after the round). Reviewer B: with no network it compared the images
with the implementing session's downloads, not with the wiki itself; it did not reproduce the browser checks, the
perceptual-hash algorithm beyond the test's recomputation or the emulator timings, did not run the
`-k "Gen17 or gen17"` selection, did not re-read the reports of Rounds 1 to 3 beyond checking Round 3's fixes, and left
criteria A to C, the loader's comments among them, to Reviewer A. Both judged the evidence on the final tree enough
for their criteria, with the whole suite, the back-test and the regression still to be run before the commit.

**Changes made between Round 5 and Round 6 beyond the findings.**
- While checking finding 4, the implementing session found that the first test of `test_fetch_hero_skill_assets.py`
  was named for more than it checks ("the module import is side-effect free and has a main guard"; it checks that the
  module, loaded at the top of the file, has `main` and `slugify`). It is now named
  `test_module_loads_and_has_main_and_slugify`; its body is unchanged.
- The patch notes' Gates paragraph lists the sixth round of corrections.
- The post-gate check (`post_gate_changes.py`) puts back thirteen blocks of the loader's comment lines, this round's
  three first; with all of them put back the counts still equal the gate run's.
- The twelve helper scripts, the census and the two audits were run again on the final tree; every output is
  identical byte for byte to its saved copy (`r6/rerun_log.txt`).

---

## Round 6 (2026-12-12): FAIL

Two fresh reviewers of the same kind, neither of them a reviewer of an earlier round, each with half of the criteria as
in Rounds 2 to 5. Both had to report PASS. Each judged the implementing session's saved outputs as documents, with the
scripts beside them, and repeated light runs.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | FAIL: one blocking finding, on wording (A and B hold); two notes |
| B | D image capture, E front-end, F nothing else broken or weakened | FAIL: one blocking finding, on wording; four notes: one on this record, one on an evidence file, two on older items |

**What they found right.** Reviewer A: the nine names, the effect texts with their ladders, the icon numbers (500624 to
500626, 500634 to 500636, 500644 to 500646) and the new `source_url` of the display cache match the saved wiki text
character for character, and the raw pages hold every key figure and phrase, 2,301.84 %, 575.00 % and all three widget
sentences among them; the classes, the generation, the entries in `hero_generations.json`, `_SUPPLEMENTAL_HEROES` and
`widget_effects.js` are right; the stat block (23.0184 and 5.75) is 2,301.84 % and 575.00 % divided by 100, each 1.07981
times Gen-16's, and the second site gives 2,301.84 % at 30 stars, the gear skills at 5 to 15 % and a level-10 Expedition
Lethality of 999.50 % (833 on its Gen-16 page); all 34 rows match the texts at level 5 in every field and stored
average, the seven pairs said to be identical field for field are, and the other rows differ only as their comments say;
the status exception now matches `_row_is_direct_damage_for_skill` wherever it is stated; the packet weights (0.1875,
0.15, 0.06 and 0.09), the cycle figures (1.094 against 1.625, about 49 %) and the redirect figure (1.60 / 0.09, about
18) hold; Bertha S3's two other encodings would act as the bullet says; Blanchette S3 runs as Cara S3 does (both fire on
turns 2, 4, 6 and so on, and both split their kills between Lancers and Marksmen at 1.43); Hendrik S3, Gordon S2 and
Lynn S1 are classed as the documents say; the 22 Gen-17 engine tests run the real build and simulation, can fail and pin
each sentence of "How the army engine runs them"; every source the documents cite says what they say, report_007 among
them (12 triggers, 27,827 kills, Infantry 70.71 % and Lancers 29.28 %, no Marksmen); every label pair of the cross-check
matches the label script's saved output (`r3/wosheroes_labels_out.txt`), and Rufus S2's and Gordon S2's labels match the
second site's raw pages; it found no fifth open reading and no more faithful encoding that would not need an engine
change; the loader's twelve Gen-17 quotes are exact, and its quotes of older skills match their sources, Molly S2's
apart (note 3 below); this record's account of Round 5's Reviewer A is true, and the "what was done" for that reviewer's
findings 1, 2, 3, 6, 7 and 8 is true in the tree, the only new error they brought in being finding 1 below; the counts
996 and 1,231 of 2,400 and 27 in 60 turns equal the saved outputs; the older items it checked (Dominic S2's inert row,
Ahmose S3's halved averages, the class rule, `K_skill` 0.15, the stale lab note on Dominic S1) are stated truly, and it
found no new one. Reviewer B: the twelve images are the right pictures (the portraits 350 x 350 headshots on the orange
ground of the Gen-16 portraits, the nine icons intact, white-framed, 128 x 128 and fitting their skill names), and the
icons are the Expedition skills (on each hero's page the icons numbered 4 to 6; 1 to 3 are the Exploration skills, 7 and
8 the gear); each of the twelve downloads of 2026-12-12 equals the repository's file byte for byte, by its own
comparison, and a pair of different files fails that comparison; the file times agree with the patch notes and this
record; the scraper keeps an icon already on disk; `prototype/avatars/manifest.json` gains three entries whose SHA-1s
and sizes the test recomputes from the files; the blocklist holds 379 entries, its image count up from 367, the test
recomputes its twelve new hashes with the real tool, and its two re-labels match the tracked names; the page changes
four data lines and has no other hero list or generation cap, and the app layer and the shell hold no other hero list;
the data scripts and the display cache add the three heroes and nothing else, the widgets at 0.15 on all three classes
as the wiki's widget sentences say; the endpoint test runs the real application and engine with nothing stubbed, and its
text check can fail; no engine file changed; the test files only add lines, the 70 new tests are there, no skip, xfail
or suppression was added and no configuration changed; the scraper tests split four, ten, four and one as the corrected
paragraph says, and the renamed test's name describes its body; every count of the scraper paragraph equals its output;
the copy of HEAD's audit is HEAD's, and the two audit reports differ in Bertha S2's and Eleanor S3's rows only; the
back-test output equals HEAD's, and the figures for the suite, the regression, the Node suite and the coverage, mutation
and oracle passes equal their outputs; the post-gate check is sound and its output matches the patch notes and this
record; the sixth round's list of corrections is complete; no test reads a changed document; the documents it checked
are true, finding 2 apart; this record's account of Round 5's Reviewer B is true, its findings 4, 5, 9 and 10 are fixed
as stated, and the Round 6 section's tables equal the summaries; the evidence index's times match the files; line
endings, a scan for secrets and `git status` are clean.

| # | Reviewer | Kind | Finding | What was done |
|---|---|---|---|---|
| 1 | A | Blocking (C, documentation) | `PATCH_NOTES.md`, Bertha S2, in a sentence added after Round 5: "of the older texts that add damage to their own troops' attack on an attack or strike count, Sonya S2's is the only one not run as a packet". The census the sentence cites counts the texts that give an effect every N attacks or strikes; the texts its output lists at its end as not matched include Ahmose S3's "damage per attack", Dominic S2's "damage dealt per attack" and Rufus S2's "extra damage for each attack", and none of the three is run as a packet (a status; a row never applied; an Attack row, which the owner's decision of 2026-10-02 names among the proxy rows). This record's Round 5 finding 7 ("the one older text of its kind") says the same. | The sentence now gives what the census found (`r5/every_nth_out.txt`): 17 older texts give an effect every two or more attacks or strikes; thirteen add extra damage on that count, twelve as packets and Sonya S2's as Attack rows; the other four are statuses that raise all troops' damage dealt (Eleonora S3, Hank S2, Nora S3) or the Attack of Lynn's Marksmen (Lynn S3). It adds that texts that add damage on every attack give no such count and are not among the 17, the three older texts of Bertha S3's template being of that kind. Round 5's finding 7 now points to this finding. |
| 2 | B | Blocking (documentation, F) | `PATCH_NOTES.md`, Tests paragraph, `test_gen17_frontend_assets.py`: "the twelve images by size and SHA-1 as downloaded and against their manifest". One test checks the twelve images by size and SHA-1 against the test's own figures and reads no manifest; another checks the three portraits against `prototype/avatars/manifest.json`; no manifest lists the nine icons. | The paragraph now says "the twelve images by size and SHA-1 as downloaded, the three portraits against their manifest". The same widening stood in this record's accounts of what Reviewer B found right in Rounds 2 to 5 ("registered in every manifest", "registered in the manifests", "registered in both manifests", "the manifests carry the files' sizes and SHA-1s"), where the reports speak only of the avatar manifests, which list the portraits (Round 2's: "No icon manifest exists to update"); those accounts now say so. Criterion D's "registered in every manifest" is met by the portraits; no manifest lists the icons. While checking the paragraph the implementing session found that its list of what the twelve tests check left out one test, the three heroes' entries in `hero_generations.json`; it is now named. |
| 3 | A | Note (cosmetic) | `wos_sim/loader.py`, the comment on Eleanor S2 quotes Molly S2 as "a 50% chance of increasing damage dealt by 10..50%"; the saved text reads "by + 10%/20%/30%/40%/50% .". The reviewer judged it within the header's leave to shorten ladders. | The quote now reads "by + 10..50%". |
| 4 | A | Note | `PATCH_NOTES.md`, the Gates paragraph's account of the third round gives the status exception in the wording the sixth round wrote; the sixth round's item says that it rewrote it. | The account now says that the third round stated the exception on "the row's stored and per-trigger values" and that the sixth round corrected it to the row's per-trigger value; it no longer says that the third round made the Eleanor S2 passages exact (Round 5 found them inexact). |
| 5 | B | Note (cosmetic) | This record, Round 5 finding 5: "the record is 66 KB" gives binary kilobytes beside figures in thousands of bytes (155, 146 and 54 KB); the record was 67,768 bytes. The index's "about 70 KB, large" held. | Now "the record was 68 KB". With this round's entry the record is over 70 KB, and the index row now reads "over 70 KB, large". |
| 6 | B | Note (an evidence file, not the tree) | `light_r6/summary.txt` ends "finished 2026-12-12T15:08:50Z", but the `-k "Gen17 or gen17"` run it reports wrote its output at 15:08:59 UTC: that line was added after the summary was written. The evidence index and this record give the right span. | That set was run after the script that wrote the summary, and its line was inserted (`r6/final_runs.sh`). Round 7's light sets are run by one script that runs every set before it writes the "finished" line (`r7/run_light7.sh`). |
| 7 | B | Note (older) | After this round's test runs the avatar manifest stood at 33 lines added and 6 removed (Reviewer A noted that its runs may have rewritten it). | Put back after the round: 27 lines added, none removed. |

Reviewer B also checked the older item on the byte-order mark: `UX_BACKLOG.md` (line 17) says the page's first line
carries one; that line is not in the diff, so its state is HEAD's (the patch notes say it has none), and the page and
both data scripts hold no double-encoded character. On the size of the change it agrees with the Reviewer B of Rounds 2
to 5: one commit, as the Gen-16 heroes were added (ed92484), is workable and the safer choice, since the pieces depend
on each other (the asset test imports `GEN_STAT` and `_SUPPLEMENTAL_HEROES`, the audit test the scraper's `page_url`,
and the regression module expects generations 1 to 17); a split would need the order (1) the engine data with its tests
and the regression module, (2) the scraper, assets, manifests and blocklist, (3) the audit, (4) the front-end and the
endpoint test, (5) the documents.

**What the reviewers said they could not verify in Round 6.** Both: the implementing session's runs, the whole suite,
the back-test, the regression and the audits among them, which their shells refuse; they judged the saved outputs as
documents. Reviewer A: it did not read the helper scripts' source and checked their outputs against the engine code, the
loader rows, the saved texts and the raw pages where a figure mattered; the counts 996, 1,231 and 27 come only from
those outputs (the tests pin rate bands and existence); it did not read Reviewer B's material
(`post_gate_changes_out.txt`, the mutation log) and took the implementing session's word that its part changed after the
gate run only in comment lines and one string of research code; it did not re-read Elif S2's text for the "troops'"
precedent, which Round 3 confirmed. Reviewer B: it read `post_gate_changes.py`, `refetch_images.py`, `scraper_claims.py`
and `png_dims.py`, not the mutation and oracle drivers, `cov_lines.py`, `run_gates.sh`, `run_light.sh` or
`ctrl_scan.py`; with no network it compared the images with the implementing session's downloads, not with the wiki; it
did not reproduce the browser checks, the perceptual-hash algorithm beyond the test's own recomputation or the emulator
timings of the "Held" paragraph; it checked this record's accounts of Rounds 1 to 4 against their reports in four rows
only, judged the added lines of `test_pvp_turn_engine.py` by counts and searches, and left criteria A to C to Reviewer
A. Both judged the evidence on the final tree enough for their criteria, with the whole suite, the back-test and the
regression still to be run before the commit.

**Changes made between Round 6 and Round 7 beyond the findings.**
- Bertha S2's bullet in the patch notes also names Ahmose S1, whose "pauses the attack once every four times" gives an
  effect on a count of attacks in words the census does not match (the census lists it among the texts it did not
  match): a status that cuts damage taken for 2 turns and adds no damage, stored on the five-turn cycle measured and
  approved on 2026-09-30 (`r7/rows_ahmose_s1.txt`). A wider word scan (`r7/count_words_scan.py`, output
  `r7/count_words_scan_out.txt`) lists 21 saved texts the census does not match; Ahmose S1's is the only one among them
  that gives an effect every two or more attacks, the others counting turns or rounds or acting on each attack. Round
  3's finding 1 points to this item.
- The patch notes' Gates paragraph lists the seventh round of corrections.
- This record's account of the reviewers' tool limits adds the commands refused in Round 6 (`git check-attr`, `uniq`).
- The post-gate check (`post_gate_changes.py`) puts back fourteen blocks of the loader's comment lines, this round's one
  first; with all of them put back the counts still equal the gate run's.
- The twelve helper scripts, the census and the two audits were run again on the final tree; every output is identical
  byte for byte to its saved copy (`r7/rerun_log.txt`).

---

## Round 7 (2026-12-13): in progress

Two fresh reviewers of the same kind, neither of them a reviewer of an earlier round, each with half of the criteria as
in Rounds 2 to 6. Both must report PASS.

| Reviewer | Criteria | Verdict |
|---|---|---|
| A | A data capture, B codification, C interpretation | not yet reported |
| B | D image capture, E front-end, F nothing else broken or weakened | not yet reported |

**Gates run by the implementing session** (saved outputs given to the reviewers, labelled as the implementer's). They
ran on 2026-12-10 from 04:42 to 04:52, the owner's time, on the tree as it then stood.

| Gate | Result |
|---|---|
| `py -m pytest` | 1648 passed, 8 skipped, 21 xfailed (HEAD: 1578 passed, 8 skipped, 21 xfailed; the difference is the 70 new tests) |
| `py -m wos_sim.backtest` | VERDICT PASS; ratchet 39 / 39 baseline rows, 0 improved, 0 dropped; output identical to HEAD's line for line |
| `py -m wos_sim.regression` | ALL GREEN |
| `py -m wos_sim.skill_source_audit` for Aiden, Bertha, Eleanor | 3 checks, 0 non-ok each, from the saved text and with `--live` |
| the same for all 60 heroes | 163 checks, 15 non-ok, from the saved text and with `--live` alike (the 15 are older heroes' rows) |
| Node suite of the shell | 262 tests, 261 pass, 1 skipped, 0 fail (the same at HEAD) |
| `uvx ruff@0.17.1 check` over the 13 changed or new Python files (evidence, not a gate: the repository has no lint configuration) | 0 findings on lines this work added or changed |
| Line coverage of the changed code (standard library trace; evidence, not a gate: the repository has no coverage tool) | 127 of the 128 changed code lines run under the tests; the other is the regression module's own expectation |
| Mutation check of the Gen-17 tests | 787 single changes to the data; each fails at least one test |
| `git diff --check`; control characters in changed text files | clean; none |

**After that run: the final tree.** What changed after it (`post_gate_changes_out.txt` lists every file written after
the run began, with its time):
- documents: `PATCH_NOTES.md`, `docs/HERO_KITS.md`, `docs/PROC_CATALOG.md`, `docs/GEN16_AUDIT.md`, `CONTEXT_INDEX.md`,
  `TOOLS.md`, the `ENGINE_REBUILD/QA_REPORT.md` banner and this record. No test reads them;
- comment lines only: fourteen blocks in `wos_sim/loader.py` and one in `wos_sim/skill_source_audit.py`. With the old
  lines put back, both files have the same syntax tree and the same tokens outside comments;
- one string of research code: the note of the Eleanor S2 entry of `WORDING_LEFT` in
  `wos_sim/formula_research/lab_engine/heroes.py`, with a clause added at its end. With the old string put back, the
  syntax tree has the same shape and differs in that string only;
- two test files: `test_server.py` (the Gen-17 endpoint test also compares the nine effect texts with the display cache
  word for word; two imports) and `test_fetch_hero_skill_assets.py` (one blank line; after Round 5 its first test
  renamed, the body unchanged);
- the avatar manifest `wos_sim/data/avatars/manifest.json`, listed as written after the run because every run that loads
  the hero profiles rewrites its paths and the implementing session puts them back after each one
  (`normalize_manifest.py`). It stands at 27 lines added against HEAD and none removed, as at the gate run
  (`gates_final5/summary.txt`).

Every edit made after the run to the three non-test code files was kept as its old and new text, and so was the renaming
of the test (the two test-file edits of Round 2 were not; the light runs below include the Gen-17 test of
`test_server.py`, which the edit extended, and the whole of `test_fetch_hero_skill_assets.py`). With all of the
code-file edits put back, each of the three files has as many lines added or changed against HEAD, counted the way the
gate run's coverage script counts them, as that run found: 223, 46 and 22 lines, of which 68, 28 and 5 carry code
(`gates_final5/cov_lines.txt`; `post_gate_changes_out.txt`). A count cannot show an edit that leaves it the same, such
as one inside a line already changed; the Gen-17 rows are pinned field by field by tests that pass on the final tree.

The light sets were run again on the final tree by the implementing session, on 2026-12-12 from 23:52 to 23:53, the
owner's time:

| Light run on the final tree | Result |
|---|---|
| `test_pvp_turn_engine.py -k TestGen17` (the two Gen-17 engine classes) | 20 passed, 70 deselected, 1778 subtests passed |
| `test_pvp_turn_engine.py -k "Gen17 or gen17"` (the two classes, and the two older classes' Gen-17 tests: the heroes load with their full rows; the trio's skills are named in the replay log) | 22 passed, 68 deselected, 1778 subtests passed |
| The three new test files | 44 passed, 116 subtests passed |
| The front-end's style guard (`test_ui_style_guard.py`) | 7 passed |
| The lab wording-family tests | 18 passed |
| The Gen-17 tests of `test_server.py` and `test_validate.py` | 2 passed, 17 deselected, 1 warning, 12 subtests passed (the warning is Starlette's deprecation notice for the test client FastAPI uses; the whole suite shows it at HEAD too) |
| The six changed non-test Python files compile; `git diff --check`; control characters | yes; clean; none |

**Held: the whole suite, the back-test and the regression run on the final tree.** A MuMu emulator session had been live
on the machine since 01:50 on 2026-12-09, before this work began (21:43 that day), and the owner's standing rule for
test runs is that they must not interfere with one. The implementing session noticed the session only at 09:03 on
2026-12-10, so the gate runs above and the earlier ones of this work ran beside it. From then on only light runs were
made. The machine was restarted on 2026-12-11. When the work resumed on 2026-12-12 an LDPlayer session (since 17:11 that
day) and a BlueStacks session (since 17:21) were live; BlueStacks was started again at 22:25 and 22:28, and one more
BlueStacks player at 23:58. The LDPlayer session had closed by 23:41; BlueStacks was still live at 00:08 on 2026-12-13,
so the hold went on, and the reviewers were told to run nothing heavier than the Gen-17 test sets. The run on the final
tree is to be made when no emulator is live or the owner allows it, and before the change is committed.

**2026-12-24: the run on the final tree, and the push for the owner's own testing.** The owner asked on 2026-12-24 to
"deploy all the Gen-17 mechanics into localhost and into Github" so that he can test them. The final tree (every file
as last written on 2026-12-12 and 2026-12-13; the avatar manifest put back to 27 lines added, none removed) was run by
the implementing session from 13:35 to 13:52, the owner's time:

| Gate on the final tree | Result |
|---|---|
| `py -m pytest` | 1648 passed, 8 skipped, 21 xfailed, 2306 subtests passed in 644 s (the same counts as the run of 2026-12-10) |
| `py -m wos_sim.backtest` | VERDICT PASS: every lab row in the baseline still reproduces (39 of 39) |
| `py -m wos_sim.regression` | ALL GREEN |
| `git diff --check` | clean |

These runs broke the hold above: BlueStacks (three players) and an LDPlayer session were live throughout, and the
implementing session ran the gates and a simulator study beside them; it told the owner the same day. Round 7 has
still not been run. The branch was pushed for the owner's testing, not as a QA pass: criteria A to F still need both
reviewers' PASS before anything goes further.

This section is replaced by the reviewers' verdicts and findings when they report.
