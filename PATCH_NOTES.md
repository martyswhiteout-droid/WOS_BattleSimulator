# Patch notes

Newest first. Engine changes carry their gate results (`py -m wos_sim.backtest` = G12, `py -m pytest wos_sim`, `py -m wos_sim.regression`).

## 2026-12-09 -- Gen-17 heroes: Aiden (Infantry), Bertha (Lancer), Eleanor (Marksman) added end to end; the wiki scraper and the source audit follow the wiki's new hero-page address

**Heroes.** All three are Legendary, generation 17, sourced from https://whiteoutsurvival.wiki/hero/<name> and https://wosheroes.com/heroes/generation-17-heroes/. Aiden is Infantry (exclusive gear "Burning Fist"), Bertha is Lancer ("Adjudicator"), Eleanor is Marksman ("The Warden"). Added the way Gen-16 was on 2026-09-28 (no workbook edit; recipe in `TOOLS.md` section "Add a new hero generation"). Exploration skills and the exclusive gear's Exploration skills are not part of the expedition engine, as for every earlier generation.

**Stat block (PROVISIONAL).** `wos_sim/hero_stats.py` `GEN_STAT[17]` and `prototype/index.html` `HERO_GEN_STAT[17]` = (23.0184, 5.75): the wiki's max-star Expedition Attack/Defense 2,301.84 % divided by 100, and the exclusive gear's Troop Lethality/Health 575.00 % divided by 100. Both figures are 1.0798 times the Gen-16 pair (21.317, 5.325). Labelled PROVISIONAL until the first Gen-17 stat panel is captured, exactly as Gen-16's block was. A discrepancy was noted and NOT used: the wosheroes.com exclusive-weapon table shows a different "Exp. Leth% / Exp. HP%" column (Lv10 999.50 % for Gen-17, 833 % for Gen-16) that does not match the wiki gear figures the repo's stat mapping is built on (575.00 % / 532.50 %); the wiki figures were used, consistent with Gen-15 and Gen-16.

**Cross-check on the second reference site.** https://wosheroes.com/heroes/generation-17-heroes/ (read 2026-12-09) agrees with the wiki on every figure used: class, generation 17, rarity Legendary, Expedition Attack / Defense 2,301.84 % at 30 stars, the five-level ladder of all nine expedition skills, and the three gear skills' 5 % to 15 %. Its value labels, set beside those of the older skills the rows follow (the older generations' pages on the same site, saved 2026-12-12): Bertha S3 carries "Extra Damage Up 12..60 %" and "Enemy Damage Taken Up 5..25 %": the two labels of Ahmose S3 and of Dominic S2, with the same values (Rufus S2's first label is "Damage Up"). Bertha S2: "Extra Damage Up" (Ursar S3) and "Attack Up" (Sonya S2). Eleanor S2: "Extra Damage Up 20..100 %" (Viveca S2, same values) and "Damage Up 8..40 %" (the label of Gordon S2's one-turn damage increase). Aiden S1 has Gisela S2's line, Aiden S2 has Estrella S2's two lines, Bertha S1 has Hank S1's, Eleanor S1 has Estrella S1's. Aiden S3 shows "Attack Up 10..50 %", the stat of his own rows; Hendrik S2, whose form they follow (a buff for all troops on a turn cadence), buffs Defense ("Defense Up 6..30 %"). Eleanor S3 shows a bare "Values 12..60 %"; Wayne S2 and Cara S3, whose form her row follows, carry "Extra Damage to Lancers Up" and "Extra Damage to Marksmen Up". The one disagreement is the gear's Lethality / Health figure, in the stat-block paragraph above.

**Skills: 34 rows in `wos_sim/loader.py` `_SUPPLEMENTAL_SKILL_ROWS` (level 5), each following an existing row that the engine already runs, named in the table below. The older skill's words are not always the new text's, and four readings are left OPEN (listed below). No engine code changed. Besides its two data tables, `wos_sim/loader.py` changed in one line: the fallback note of a supplemental hero profile (`load_hero_profiles`) now names the hero's own generation where it said "Gen-15" for every generation. No profile carries that note today, because every supplemental hero is also in `hero_generations.json`, whose profile is made first.** Row counts per slot: Aiden S1 3, S2 6, S3 3, Widget 3; Bertha S1 3, S2 2, S3 2, Widget 3; Eleanor S1 3, S2 2, S3 1, Widget 3.

| Hero and skill | Wiki effect at level 5 | Encoding (the existing row it follows) |
|---|---|---|
| Aiden S1 Starfire Wall | Infantry under Aiden's command have a 40 % chance of a field giving troops +50 % Defense for 1 turn | chance-based: one 40 % roll per turn, +50 % Defense on all three classes for that turn (Gisela S2, field for field; Aiden's text says "troops'" where Gisela's says "all Troops'", and the catalog stores "troops'" without "all" on all three classes, as for Elif S2 and Wu Ming S3); average 0.20 |
| Aiden S2 Scarlet Brigade | troops' Attack +15 %, Defense +10 % | passive, all three classes (Estrella S2, field for field) |
| Aiden S3 Rush | every 2 turns, all troops' Attack +50 % for 1 turn | timed: every 2 turns from turn 2, all three classes, for that turn (Hendrik S2's form, a stat buff for all troops on a turn cadence); average 0.25 |
| Aiden widget Guardians of Iron | Defender troops' Attack +15 % | Garrison-only Attack +15 %, all classes (Estrella widget, field for field) |
| Bertha S1 Dissection | friendly Squad Lethality +25 % | passive, all three classes (Hank S1, field for field) |
| Bertha S2 Vengeance | every 2nd Lancer attack: its damage +125 %, and Marksmen +30 % Attack for 1 turn | every 2nd Lancer strike: a skill packet worth 125 % of that attack (Ursar S3's packet row; whether the game means a lift of that attack at full weight is OPEN, see the four readings below) and Marksman Attack +30 % for that turn (Sonya S2's Attack rows); averages 0.625 and 0.15 |
| Bertha S3 Lethal Precision | Lancers deal +60 % bonus damage per attack and inflict Weakness for 1 turn; weakened targets take +25 % damage | on every Lancer strike's turn: the Lancers' damage dealt +60 % on both channels, a status and not a packet (Ahmose S3's row, the one row of this game template that works as a damage-dealt increase in the army engine), and the struck target's damage taken +25 % on both channels (Ursar S3's target row); averages 0.60 and 0.25 |
| Bertha widget Antibodies | Defender troops' Lethality +15 % | Garrison-only Lethality +15 %, all classes (Seigel widget, field for field) |
| Eleanor S1 Theoretical Advantage | enemy Defense -25 % | enemy Defense -25 % on all three classes (Estrella S1, field for field; a stat cut divides, Test E 2026-10-10) |
| Eleanor S2 Pierce Caliber | Marksmen have a 50 % chance with each attack of dealing 100 % extra damage, and Marksman damage inflicted +40 % for 1 turn | one 50 % roll per Marksman attack; on a hit a skill packet worth 100 % of the attack (Viveca S2's row) and a second packet worth 40 % of it on the same roll (a per-attack chance of more damage is a direct-damage proc, as Molly S2's, by the owner rule of 2026-10-01; the same rule's clause on texts that give a duration points to a one-turn status instead, which this skill's rows cannot hold: OPEN, see below); averages 0.50 and 0.20 |
| Eleanor S3 Trajectoids | Marksmen deal +60 % damage to enemy Marksmen per 2 attacks | every 2nd Marksman strike: an extra skill packet worth 60 % of the attack that goes past the front to the enemy Marksmen only, while the normal attack still lands on the front (the engine's form for Wayne S2 and Cara S3, whose rows aim at one enemy class the same way; whether the game does that, and at that size, is OPEN, see the four readings below); while no enemy Marksmen stand it still triggers and deals nothing; average 0.30 |
| Eleanor widget Doom Patrol | Rally Squad Lethality +15 % (the wiki's text drops the first letter: "leanor's ...") | Rally-only Lethality +15 %, all classes (Viveca widget, field for field) |

**How the army engine runs them** (checked through `construct.build` -> `skill_defs_from_matchup` -> `simulate_turns`, 2,000,000 troops a side; pinned by the tests below).
- **Aiden.** S2 sits in the passive skill pile from turn 1 (Attack 0.15, Defense 0.10, all classes). S1 is one roll a turn (996 of 2,400 turns over 40 seeds, 41.5 %) and lifts the Defense pile of all three classes from 0.10 to 0.60 on its turns only. S3 fires on turns 2, 4, 6, ... and lifts the Attack pile from 0.15 to 0.65 on those turns only. S1 and S3 go on working while any of the side's troops stand, Infantry or not, as Gisela S2 does.
- **Bertha.** S1 puts +0.25 Lethality on all classes. S3 is active on every turn the Lancers strike: Lancer damage x1.60 on the normal attack and on skill packets, and the enemy's front class takes x1.25 from every hit (the status follows the front as it changes). S2 fires on turns 2, 4, 6, ...: under S3 its packet and the Lancer strike are both x2.00 against the weakened front, and the Marksmen's Attack pile is +0.30 on those turns. With no Lancers S2 and S3 never fire; S1 still applies. S3 is always on, so the battle replay does not flash it turn by turn (the display rule for always-on skills, as for Ahmose S3); the Skills tab counts its triggers.
- **Eleanor.** S1 divides enemy Defense by 1.25 on all classes. S2 rolls once per Marksman attack (1,231 of 2,400 turns over 40 seeds, 51.3 %) and deals two packets in the ratio 1 : 0.4; it is never a damage-dealt status. S3 fires on turns 2, 4, 6, ... at the enemy Marksmen behind the front; when the enemy has no Marksmen it still triggers on those turns (the trigger is counted and shown in the replay) and deals nothing. On a side with no Marksmen of her own S3 never triggers and S1 still applies; S2 still rolls, and on the turns it comes up it is counted and shown in the replay and kills nothing (the older rule reported below; Viveca S2 does the same).
- **Widgets and joiners.** One widget definition each: +0.15 in the special pile of all three classes, only on the named role and only when the widget is not already in the panel. As joiners the three bring Skill 1 only (Bertha's Lethality, Eleanor's Defense cut, Aiden's 40 % roll).
- **What a packet is worth here.** The army engine multiplies every hero damage packet by `TURN_PARAMS["K_skill"]` = 0.15 (engine-wide; "still fitted" in the code and in the entry of 2026-10-02 below). So Bertha S2's 125 % packet lands as 0.1875 of a Lancer strike, Eleanor S2's two as 0.15 and 0.06 of a Marksman strike, Eleanor S3's as 0.09. Stat rows and Bertha S3's two statuses are applied in full. Every existing hero is weighted the same way (Ursar S3, Viveca S2, Wayne S2); nothing was changed for Gen-17.

**Four readings the text leaves open, and what was chosen (UNMEASURED: no Gen-17 battle report exists and nothing in the Type-1 corpus uses these heroes).**
- **Bertha S2, "empowers every 2nd Lancer attack, increasing its damage by 125 %".** Read word for word, that one attack deals 2.25 times a Lancer strike. It is coded as Ursar S3's "Lancers deal 20%/40%/60%/80%/100% extra damage every 2 attacks" is (a skill packet worth 125 % of the attack on the turn of the second strike), and the army engine weights every packet at 0.15, so the second attack counts 1.1875 strikes here. The lab engine reads two older texts the word-for-word way: Ligeia S3's "increasing Marksmen's damage by 20%/40%/60%/80%/100% against the target every 2 attacks" and Sonya S2's "making her Lancers deal 15%/30%/45%/60%/75% more damage every 2 attacks" each lift their class's normal attack on that turn there, credited to that attack (`lab_engine.heroes.NORMAL_CHANNEL_ROWS`: Ligeia S3 because the workbook codes its row on the normal channel, three real reports consistent with that but not decisive; Sonya S2 rebuilt from the catalog's Attack proxy, ASSUMED, no Sonya S2 report read). The army engine runs Ligeia S3's row as a packet, as it runs Bertha S2's, and holds Sonya S2's as a Lancer Attack lift for that turn, one of the proxy rows the owner kept at face value on 2026-10-02 (`GAME_RULES.md`). That decision is about the rows the catalog already held and does not ask for new proxy rows. A census of the 172 saved texts (`docs/GEN17_QA_GATE.md`, Round 3, finding 1) finds 17 older texts that give an effect every two or more attacks or strikes. Thirteen add extra damage on that count: twelve as packets, Sonya S2's as Attack rows. The other four are statuses that raise all troops' damage dealt (Eleonora S3, Hank S2, Nora S3) or the Attack of Lynn's Marksmen (Lynn S3). One more older text counts attacks in other words: Ahmose S1 "pauses the attack once every four times" (the census lists it among the texts it did not match), a status that cuts damage taken for 2 turns and adds no damage, stored on the five-turn cycle measured and approved on 2026-09-30. So Bertha S2's damage clause takes the packet form, Ursar S3's (her Marksmen's +30 % Attack for 1 turn is a stat buff, written as Sonya S2's Attack rows are). Texts that add damage on every attack give no such count and are not among the 17; the three older texts of Bertha S3's template (next bullet) are of that kind. Written as the text states it (125 % a trigger, for that attack's turn), a friendly damage-dealt row cannot code the word-for-word reading: it is run as a packet on two counts, because it lasts one turn and because its per-trigger value is 100 % or more (`pvp_turn_engine._row_is_direct_damage`); the one exception a row's own data can make, a row beside a damage-taken row in the same skill, holds only under 100 % (`_row_is_direct_damage_for_skill`: Bertha S3's case; the function's other exceptions name heroes: Renee S2 and S3, Lynn S1). Over the two-turn cycle the Lancers deal 1.094 strikes a turn as coded and 1.625 under the word-for-word reading: if that is what the game does, Bertha's Lancers hit about 49 % harder than the engine computes (Ursar S3 is weighted the same way). The lab engine lists the skill in `WORDING_LEFT` with its pile membership OPEN. A lab battle with Bertha leading Lancers would settle it.
- **Bertha S3, "+60 % bonus damage per attack".** Three older heroes carry the same game template under three different encodings (Ahmose S3, Dominic S2, Rufus S2). Ahmose S3's is the only one that works as a damage-dealt increase in the army engine, so Bertha follows it, on both channels because a damage-dealt increase is measured to reach the bursts (`GAME_RULES.md` section 6v, verdict of 2026-10-07/08; M03). Coded as Dominic S2's row is (lasting one attack), the +60 % would never act, since the army engine never applies a status that lasts attacks or strikes; coded as Rufus S2's is, it would be a +60 % Lancer Attack in the skill pile, where it adds to the other hero skills' Attack increases, in place of a +60 % in the damage-dealt pile.
- **Eleanor S2, "+40 % Marksman damage inflicted for 1 turn".** The text reads as a damage increase with a duration, rolled on each Marksman attack. The owner rule of 2026-10-01 (`GAME_RULES.md` section 3) has two clauses that pull apart here. Per-attack skills that deal damage directly are direct-damage procs; Molly S2's "a 50% chance of increasing damage dealt", which gives no duration, is one. Per-attack skills "whose text GIVES a duration" are "genuine multi-turn statuses and last as written"; the rule's examples all say "for 2 turns" (Greg S2, Alonso S2, Rufus S3). Eleanor's clause gives a duration of one turn. It is coded as a direct-damage proc: a second packet worth 40 % of the attack on the same roll. A one-turn status cannot be written as a row of this skill. The army engine runs every friendly damage-dealt increase lasting one turn or less as a packet (`pvp_turn_engine._row_is_direct_damage`) unless a damage-taken row stands in the same skill, the row's per-trigger value (its stored value when it has none) is under 100 % and it is not on the Skills channel (Bertha S3's case), or the hero is named in `_row_is_direct_damage_for_skill` (Renee S2 and S3; Lynn S1, whose "40% chance of increasing damage dealt ... for all troops" runs as a one-turn status that way). Hendrik S3's row has this row's side, class, channel, 40 % and one-turn duration and runs as a packet on that count alone, as Gwen S3's does; both texts deal damage directly (Hendrik S3 "dealing ... damage to all enemies", Gwen S3 "dealing ... extra damage to all ennemies", so spelled in the saved text). Gordon S2's increase "for 1 turn" also runs as a packet, though its 150 % would make it one anyway; the research lab engine reads Gordon S2's wording as an increase (FAMILY 2) and leaves Molly S2's per-attack wording, and Eleanor's clause with it, as a packet (`WORDING_LEFT`). So the status reading needs an invented row or an engine change, and this change makes neither. On the normal attack the packet equals a one-turn increase at face value (+40 % of the attack). It differs in two ways: an increase would also lift the skill's own 100 % packet and Skill 3's packet on that turn (2.00 x 1.40 against 1 + 1.00 + 0.40), and it would not carry the 0.15 packet weight. The reading is OPEN; a lab battle with Eleanor would settle it.
- **Eleanor S3, "60 % increased damage to enemy Marksmen per 2 attacks".** Coded in the army engine's standing form for damage "to enemy <class>" on an attack cadence. Wayne S2 ("On every other attack, his Marksmen deal ... extra damage to enemy Lancer and ... extra damage to enemy Marksmen") and Cara S3 are stored as rows aimed at one enemy class, as Eleanor's is; Blanchette S3 carries Cara S3's damage clause and figures, with "every 2 strikes" where Cara's says "every two attacks"; it is stored otherwise and runs the same (packets aimed at the enemy Lancers and Marksmen on the same turns). On every second Marksman attack an extra skill packet goes past the front to the enemy Marksmen while the normal attack still lands on the front, and the packet carries the 0.15 weight: 0.09 of the hit a Marksman strike would land on them. "Per 2 attacks" is read as the game's "every 2 attacks" (Ursar S3). The repository already holds this form to be unmeasured and probably too small. For Cara S3, `ENGINE_HANDOFF_winprob_surface_what_varies.md` (addendum of 2026-09-10) asks for a redirect instead (every second Marksman attack lands on the named classes at the stated bonus in place of the front, with no packet weight), `wos_sim/formula_research/STAGE8R_DESIGN.md` row A10 keeps the present form as "unmeasured; keep, flagged", and `docs/GEN16_TACTICS.md` says to treat Cara's rank as a floor. Eleanor S3 inherits that: under the redirect reading every second attack of her Marksmen would land on the enemy Marksmen at 1.60 strikes, about 18 times the packet, and the front would be spared that attack. A third reading, a lift of her Marksmen's own hits that counts only when the struck class is Marksmen, has no exact form a row can take. The engine has lifts of one class's hits on one struck class, but only troop skills and per-attack chance curses write them (`_Mods.add_dd` with a struck class; `add_curse` for Mia S1 and Flora S1), and no hero row on an attack cadence reaches them; the enemy class a hero row aims at (`specific_target`) is read only by the packet builder (`pvp_turn_engine._skill_packets`). The nearest form is a damage-taken status on the enemy Marksmen, a Foe row with the Marksmen as receiver, as Ahmose S3's second row is on enemy Infantry. It counts only when Marksmen are struck, but it lifts every hit they take while it is up, from Eleanor's Infantry and Lancers and from skill packets too, where the text lifts her Marksmen's hits only, and it puts on the enemy a damage-taken status the text does not name; so it was not chosen. A battle report in the repository lists a skill of this wording with kills of its own (`wos_sim/data/reports/report_007.json`: the enemy captain's Blanchette S3, 12 triggers, 27,827 kills, against a garrison of Infantry and Lancers), which fits a packet of its own or a redirect; it does not show the class the kills fell in, and one report with chance skills in it is never a fitting target. No rule was changed here: it would change Wayne, Cara and Blanchette with her. A lab battle with Eleanor leading Marksmen only would settle it, by the enemy Marksmen's losses while their Infantry still stands.

**Found while checking; reported, not changed (all of it predates this change).**
- **Dominic S2's damage bonus is inert in the army engine.** His "+60 % damage dealt per attack" row is stored on the Normal channel with a duration of "1 Attacks", and `pvp_turn_engine._row_active_for_effect` never applies a modifier row whose duration unit is Attacks or Strikes, so his Lancers get nothing from it today (his +25 % target row does apply, to normal attacks). The lab engine already re-reads the row (`lab_engine.heroes.DAMAGE_DEALT_REREAD`). Bertha S3 was first copied from it and was inert too, which is how it was found.
- **A hero's chance skill or turn-cadence skill goes on when the hero's own troop class has fallen, or was never on the side**: `pvp_turn_engine._skill_is_alive` asks only that some of the side's troops stand, and when none of the classes a skill names stands `_trigger_count_for_skill` counts the trigger on the hero's own class slot. A buff or a cut goes on applying (Gisela S2 and Ursar S2, and so Aiden S1 and S3). For a class the side never deployed that is the lab's rule as well: `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` row 22 has a turn-cadenced buff without a packet of its own not tied to its class (MEASURED: Gordon S2 fires with no Lancers deployed), and the lab engine reads a chance buff the same way (`lab_engine.heroes.tied_classes`). A chance damage skill goes on being counted and shown in the replay while it kills nothing (Viveca S2, and so Eleanor S2: 27 triggers in 60 turns on a side without Marksmen, no kills). There the army engine departs from row 22, which has a skill with a damage packet of its own neither triggering nor counted when its side deployed none of the class (MEASURED on Sonya S3, a packet every 5 turns, and on Gordon S1, a packet every 2 attacks; adopted by analogy for the other tied skills; the row's third measured skill, Sonya S2, has no packet of its own and is tied by its strike counter); the row itself records that the army engine does not apply it. A skill counted in strikes stops with its class (Ursar S3, and so Bertha S2 and S3 and Eleanor S3), as row 22 has it. A class that falls during a battle is not measured.
- **The older heroes' saved skill texts still carry the stray space the scraper used to leave** (57 lines of `hero_skills.json` read like "20% ." where a bold level ladder ends a sentence). The scraper is corrected (below), but only the three new heroes were captured again: a capture of the whole roster would also bring in the wiki's current wording where it has changed since the cache was made, and those texts have engine rows behind them. Seen on 2026-12-10: Wu Ming S1 now reads "reducing his infantry's damage taken ... from skills by 6%/12%/18%/24%/30%" (the cache says "his troops'" and "18%/34%/30%"; the engine rows already apply it to Infantry only, at 25 % and 30 %); Freya S2 is reworded ("giving Lancers' normal attacks a 50% chance of executing "Reap"") with the same figures; Hendrik S3 is titled "Dagon's Heir" on the wiki and "Dragon's Heir" in the cache.
- **The display cache's heading still names the old address.** Through an `--only` capture `hero_skills.json` keeps its top-level `source` (`https://www.whiteoutsurvival.wiki/heroes/`) and `generated_at` (2026-07-06), and the 57 older heroes keep their old `source_url` (which still redirects to the new page). Only a capture of the whole roster rewrites them.
- **The loader writes a tracked file on every run.** `loader.load_hero_profiles` rewrites `wos_sim/data/avatars/manifest.json` whenever profiles load, and for a hero whose portrait comes from `prototype/avatars/` it records the absolute path of the checkout it runs in (six such entries at HEAD, nine now). Running the tests in another checkout than the main one therefore leaves the file modified. Here the paths were put back to the committed form, so the file's diff is the three new heroes' entries only (27 added lines).
- **`UX_BACKLOG.md` section 0 says line 1 of `prototype/index.html` carries a byte-order mark.** The file has none at HEAD and none now (its first bytes are `<!d` in both). The section's self-check for double-encoded characters returns 0 on the page and on its two data scripts.
- **The production shell's generation badges stop at generation 14.** `shell/assets_prod/manifest.json` (written by `shell/assets_prod/generate_badges.py`, last changed on 2026-08-07) lists `gen.1` to `gen.14`, so generations 15, 16 and 17 have no badge; the Gen-15 and Gen-16 heroes were added without one too. The prototype does not use these files. To be settled before anything is promoted to production.
- **The lab engine's note on Dominic S1 is out of date.** `wos_sim/formula_research/lab_engine/heroes.py` (`RETAGGED_BOTH`) reads his damage-dealt row on both channels "by wording (untested on a Kills row)" and gives a deciding test for it, while `GAME_RULES.md` section 6v records M03 (2026-10-09), in which the burst with Dominic at level 5 matches the damage-dealt pile, and the lab register's row 4 marks that pile MEASURED with M03 among its evidence. Bertha S3's bullet above cites M03; the research note was not changed.

**Lab engine (research code, not wired to the app).** `wos_sim/formula_research/lab_engine/heroes.py`: Bertha S3's Weakness joins `TARGET_DT_ROWS` (family 1, timed, ADOPTED by wording); Bertha S2 and Eleanor S2 are listed in `WORDING_LEFT` as near misses with their reasons; which pile Bertha S3's bonus belongs to is recorded as OPEN. Eleanor S3's text carries none of the families' wordings; a comment notes it beside Blanchette S3, Cara S3 and Wayne S2, the target-class bonuses that family 3 leaves out. `wos_sim/formula_research/test_lab_engine_wording_families.py` gained one family-1 wording ("targets take ... increased damage", the Gen-17 text); no existing pattern or assertion was changed.

**Assets and data.** `wos_sim/data/hero_generations.json` gained the three entries (generation 17, troop class), each at its alphabetical place. Fetched with `py scripts\fetch_hero_skill_assets.py --only Aiden Bertha Eleanor`: `prototype/avatars/Aiden.png`, `Bertha.png`, `Eleanor.png` (wiki hero_headpic_50062 / 50063 / 50064), `prototype/assets/hero_skills/{aiden,bertha,eleanor}/skill_1..3.png`, `prototype/avatars/manifest.json`, `wos_sim/data/skill_display/hero_skills.json`, `prototype/assets/skill_display.js`. `py scripts\build_widget_effects.py` regenerated `prototype/assets/widget_effects.js` (52 heroes with widget rows), and `py shell\tools\phash_blocklist.py build ...` regenerated `shell/tools/blocklist.json` (379 images: the 367 it held plus the three portraits and nine skill icons). The rebuild also re-labels two older entries with the tracked spelling of their files (`Crystal_lance.png`, `Volley.png`; their hashes are unchanged). `wos_sim/data/avatars/manifest.json`, which the loader rewrites on every run, gained the three heroes. On 2026-12-10 the three heroes were captured again with the corrected scraper (below): three texts lost the stray space before their full stop, and the three portraits came back byte for byte the same; the scraper keeps a skill icon that is already on disk, so the nine icons were not fetched again that day. On 2026-12-12 all twelve images were downloaded again from the wiki's addresses and matched the files byte for byte. The three records' `fetched_at` reads 2026-12-09T18:36 UTC, which is 02:36 on 2026-12-10 in the owner's time zone; this entry's dates are local.

**Front-end.** `prototype/index.html`: `ROSTER` gained the three heroes at its head (generation "17"), `HERO_GEN_STAT` gained `17:[23.0184,5.75]`, and the two data `<script>` tags' cache-busting query moved from `?v=20260928` to `?v=20261209`. The generation picker derives its options from `ROSTER`, so "Gen 17" appears with no further edit. `wos_sim/hero_stats.py` docstring and comments now say 1-17; `wos_sim/regression.py` expects the `GEN_STAT` range 1..17.

**Scraper fix (the wiki moved its hero pages).** `https://www.whiteoutsurvival.wiki/heroes/<slug>/` now redirects to `https://whiteoutsurvival.wiki/hero/<slug>` with new markup (`<section data-hero-panel="expedition">` holding `<article class="hero-skill-row">`); the old address now answers with the new page (same canonical address, same markup). `scripts/fetch_hero_skill_assets.py` `BASE_URL` and the extractor were updated, and portraits now come from the `hero-detail-portrait` block (fallback: the og:image meta). Checked against the cached Gen-16 Ursar record (her page as saved on 2026-12-10): the three skill names are identical; the three icons are the same files byte for byte (`hero_skill_icon_500604.png` to `hero_skill_icon_500606.png`, in the same upload folder; the page now links them on `gof-global-wiki.s3.amazonaws.com`, the cache on `gom-s3-user-avatar.s3.us-west-2.amazonaws.com`, and both answer); and the three effect texts are identical, except that the cached Skill 1 text keeps a space before its full stop, which the second of the two corrections below removes. Only the three Gen-17 pages write a level ladder with spaces around the slashes ("10% / 20%"); the other 57 write it without ("10%/20%"). The display cache keeps the Gen-17 texts as their pages write them. Two further corrections on 2026-12-10, found by asking for every hero's page at the new address (all 60 now answer 200 at the address asked for). Nora's page moved from the slug `gwen` to `norah` (`/hero/gwen` answers 404; the old `/heroes/gwen/` redirects to `/hero/norah`), so the scraper keeps her page slug apart from her icon folder's name (`PAGE_SLUG_OVERRIDES`, `page_url`). And `clean_text` gave every tag the width of a space, which left "10% ." where a bold level ladder ends a sentence: inline tags (`strong`, `span`, `em`, ...) now have no width, while block tags and line breaks still separate words. Over the 344 texts of the 60 pages' expedition skills (172 skills, a name and an effect text each) the new clean-up differs from the old in 71, all of them effect texts: a space before a full stop or a comma goes in 68 places; a number joins the sign in front of it in 7 ("+ 10%" becomes "+10%", "Attack* 6" becomes "Attack*6", as the page shows them); and in one of Mia's texts the wiki itself has no space between "by" and the ladder, which the old clean-up hid and a future capture of Mia will show.

**Audit tool.** `wos_sim/skill_source_audit.py`: `WIKI_BASE` moved to the new address and the slug table gained Gwen, Ling Xue and Nora. `--live` now cuts a page by its Expedition panel (`expedition_skill_texts`: one text per skill row, in slot order). It used to search the whole page's text for the skill titles and end the last skill at a "Special" heading, which the new pages do not have, so the third skill's text ran on into the exclusive gear's figures. A live run no longer falls back to the saved text without saying so when a page yields no skill text (it reports `missing_source`). `wiki_tokens` now reads the cadence wordings "every 2nd <class> attack" (Bertha S2) and "per 2 attacks" (Eleanor S3) as "every 2 attacks", and counts a level ladder written with spaces ("10% / 20% / ... / 50%", the form of the three Gen-17 pages) as its first and last step, as it always counted the tight form; before, every step of a spaced ladder counted, so a row coded at the wrong level would have passed. Results on 2026-12-10: Aiden, Bertha and Eleanor: 9 checks, 0 non-ok, from the saved text and with `--live`. All 60 heroes: 163 checks, 15 non-ok, from the saved text and with `--live` alike (the 15 are older heroes' rows, none of them touched here). Run on the same saved text on 2026-12-12, the audit as it stood at HEAD 76a254f gives the same report line for line but for two rows: it finds no "every 2 attacks" in Bertha S2's and Eleanor S3's texts and marks both a mismatch (17 non-ok); the change to ladder counting alters no line.

**Tests (70 new; no line of an existing test changed or removed).** `wos_sim/predictor/tests/test_pvp_turn_engine.py` (24): `TestGen17Encoding` (the per-slot row counts, all 34 rows field by field with their averages and with no scaling basis, the stat block and troop classes, and the note of a profile made by the loader's fallback, which names the hero's own generation), `TestGen17EngineSemantics` (16 tests: every skill's behaviour above, each hero leading a side that has none of the hero's own troop class, the widgets' scope, the joiner case, and all nine skills acting for a garrison captain as they do for a rally captain), the catalog-load and named-telemetry twins of the Gen-16 tests, and two `wiki_tokens` tests for the new cadence wordings. `test_validate.py` (1): the Gen-17 trio is accepted as lead heroes. `test_server.py` (1): the trio through `/api/predict` and `/api/battle` as captains of both sides and as rally joiners (the nine skill names and icons, the nine effect texts word for word as the display cache holds them, the widget slot by role, Skill 1 only for joiners, the first Rush, Vengeance and Trajectoids on turn 2 on both sides), and the static mount serving the three portraits and nine icons. New `test_fetch_hero_skill_assets.py` (19 tests. Four on the module itself: it loads and has `main` and `slugify`; `BASE_URL`; the page address; Nora's moved slug. Ten on inline HTML, among them one in the shape of the real page, where three panels carry skill rows and only the expedition panel's count; inline markup without width; a two-skill hero's empty third row. Four run the fetch of one hero with the network replaced by a table of answers and the output folders by a temporary one: the page asked for, then the portrait, its manifest entry and the three icons saved; Nora's page asked for at its new slug with her icons kept in her old folder; a page that does not answer; a page without expedition skills. One checks a fresh cache's heading). New `test_gen17_frontend_assets.py` (12 tests: `ROSTER`, `HERO_GEN_STAT` against `hero_stats.GEN_STAT` and against the two figures themselves, the cache-buster, the twelve images by size and SHA-1 as downloaded, the three portraits against their manifest, the nine effect texts word for word and free of scraping artifacts, the display cache's names and icon numbers, the two data scripts, the copy-protection blocklist's twelve hashes, the three heroes' entries in `hero_generations.json`, and agreement with the engine's hero table). New `test_skill_source_audit.py` (13 tests: the Expedition panel reader, ladder tokens, slugs, the address the audit really requests equal to the scraper's for all 60 heroes, the saved-text audit of the three heroes, a live audit on a hand-written page, a wrong cadence flagged, no fall-back to the saved text). **Mutation check (2026-12-10; every change made in memory, no file altered):** 787 single changes to the Gen-17 data: 699 one-field changes to the 34 rows, each row dropped and each duplicated, each hero's four stats, class and generation, and the generation's stat block. Every one fails at least one test. The row-table class (`TestGen17Encoding`) alone catches 785; the other two (the stat block moved to Gen-16's figures) fail the asset test's pin of the two figures. The other Gen-17 tests alone (behaviour, telemetry, validation, assets) catch 501. To judge the 286 they miss, every change was also run through a fixed set of battles on the production facade (`api.battle_timeline`; 156 battles for the hero concerned: rally captain, garrison captain, rally joiner and garrison joiner on the own side, rally captain and garrison captain on the enemy side; T6 and T11; widgets in and outside the panel; the default formation, the other side without Marksmen, the hero's side without the hero's class; two seeds; battles of 10 to 74 turns, and one long battle of 89 to 602 turns for each placement and tier). 487 changes alter the turn-by-turn result of at least one of those battles, and the other Gen-17 tests catch all 487. None of the 286 they miss alters any of them; by kind: the stored average of a row (13), the category label (34), the scaling basis (34), the damage channel (64), the target (30), the mechanic (22), the trigger unit (18), the duration, its unit or its removal (42), the frequency (13), the probability (10), and a hero's own Defense or Health figure (6). The row-table class pins every one of them. That is a statement about those battles, not about every battle the engine can run. One more change was run on the same battles by hand: Eleanor S3's row written with the three label values of Wayne S2's and Cara S3's rows (the mechanic Stats-based, the stored amount equal to the per-trigger value, the duration unit Attacks) alters none of her 156. The check found two gaps, both closed: no test read the scaling basis (workbook column Q), which the row-table class now pins for all 34 rows; and a skill row tied to one role changed garrison battles while every behaviour test ran a rally (25 changes), which the garrison-captain test now catches. A last reading of the paragraph "How the army engine runs them" against the tests, statement by statement (2026-12-10), found three that no test held: Aiden's S1 and S3 on a side without Infantry, Bertha S3 never being named in the replay log, and the count of Eleanor S3's triggers when its packet is empty. One test and two assertions now hold them. A test of Eleanor leading a side without Marksmen was added beside them; writing it showed that her S2 still rolls there, which is the older rule reported above. The behaviour tests were then run again on the 286 changes they had missed (a fourth pass): they still miss all 286, so the figures above stand.

**Gates (this tree against HEAD 76a254f; run on 2026-12-10).** `py -m pytest`: 1648 passed, 8 skipped, 21 xfailed (HEAD: 1578 passed, 8 skipped, 21 xfailed; the difference is the 70 new tests). `py -m wos_sim.backtest`: VERDICT PASS, 39 of 219 scored lab rows reproduced, ratchet 39 / 39 baseline rows, 0 improved, 0 dropped; the whole output, the 13 real battles' report lines included, is identical to HEAD's line for line. `py -m wos_sim.regression`: ALL GREEN (its hero-generation check expects generations 1 to 17 where it expected 1 to 16). `py -m wos_sim.skill_source_audit` for Aiden, Bertha and Eleanor: 3 checks, 0 non-ok each, from the saved text and again with `--live`; for all 60 heroes: 163 checks, 15 non-ok in both modes, the two reports alike. The shell's Node suite (`node --test shell/app/ocr/client/tests/*.test.mjs`): 262 tests, 261 pass, 1 skipped, 0 fail, as at HEAD. Lint, formatting, type checks and diff coverage were not run as gates: the repository has no configuration for them and no coverage tool. As evidence, `uvx ruff@0.17.1 check` (default rules) over the 13 changed or new Python files reports nothing on a line this work added or changed (90 findings on older lines of those files, 91 at HEAD). Line coverage of the changed code, measured with the standard library's trace hook while the seven test files this work added or extended run: of the 128 changed lines that carry code in the six changed non-test Python files, 127 run; the one that does not is the regression module's own expectation, which runs under `py -m wos_sim.regression`. Branch coverage was not measured. Front-end checked in a browser on the local server on 2026-12-09: "Gen 17" heads both generation pickers, the three portraits and nine skill icons load, widget notes follow the side's role, forecasts return with all nine skills named (Skill 1 only as joiners), no console or server error. Checked again on 2026-12-10 after the three heroes' texts were captured again: the page holds the clean texts, a forecast with the trio leading both sides shows the nine skill names, icons and tooltips, the twelve images are served at 350 x 350 and 128 x 128, and the console stays empty. The test, back-test, regression, audit, Node, lint and coverage runs of this paragraph were made between 04:42 and 04:52 on 2026-12-10, the owner's time. After them seven rounds of corrections were made. The first (2026-12-10) changed wording only: in this entry, in `docs/HERO_KITS.md`, in the `ENGINE_REBUILD/QA_REPORT.md` banner, in the QA record, and in two blocks of comment lines in `wos_sim/loader.py`. The second (2026-12-12, after Round 2 of the QA gate) changed wording in this entry, `docs/HERO_KITS.md`, `docs/PROC_CATALOG.md`, the `ENGINE_REBUILD/QA_REPORT.md` banner, `docs/GEN16_AUDIT.md` (row J13), `CONTEXT_INDEX.md`, the QA record and two more blocks of comment lines in `wos_sim/loader.py`; it made the Gen-17 test in `test_server.py` also check the nine effect texts against the display cache word for word, and added a blank line in `test_fetch_hero_skill_assets.py`. The third (2026-12-12, before Round 3), from the implementing session's own check of this entry against saved pages, corrected three statements (in the scraper paragraph the count of skill texts and the comparison with Ursar's cached record; in the cross-check paragraph a general sentence on the second site's value labels), named the Gen-17 pages as the spaced-ladder form in the audit paragraph and in one comment of `wos_sim/skill_source_audit.py`, said in `docs/HERO_KITS.md` what Dominic S2 shares with Bertha S3 where it said "the same words", gave the lab engine's note on Eleanor S2 (`WORDING_LEFT`, a string) the owner rule's clause on texts that give a duration, corrected two dates in `CONTEXT_INDEX.md` (its "Last audited" line gave 2026-12-12 for rows added from 2026-12-09; its row for the QA record now reads 2026-12-12), named `docs/GEN16_AUDIT.md` in the Docs paragraph below, and rewrote the Eleanor S2 passages: this entry and the loader's comment said when the army engine runs a friendly damage-dealt increase lasting one turn as a status (stated on "the row's stored and per-trigger values", which the sixth round corrected to the row's per-trigger value); `docs/HERO_KITS.md` and `docs/PROC_CATALOG.md` say that neither exception applies to the skill; four sentences that said a row cannot hold a one-turn status now say this skill's rows cannot (two in this entry, one in the loader's comment, one in `docs/HERO_KITS.md`); and this entry quotes Hendrik S3's and Gwen S3's texts each, where it gave one quote for both. The fourth (2026-12-12, after Round 3) changed wording in this entry (Bertha S2's bullet names Ursar S3's text as the model, where it said every bonus of the kind is coded so, and gives the lab engine's reading of two older texts; the class-rule bullet names the skills on which row 22 measured a packet of its own; the audit paragraph and this one say what their checks show), in `docs/HERO_KITS.md` (Bertha S2's row), in `TOOLS.md` (the audit's line in the command table and the recipe's regression note), in the QA record, and in the comments on Bertha S2 and Bertha S3 in `wos_sim/loader.py`, which now mark both readings OPEN as the comments on Eleanor's do. The fifth (2026-12-12, after Round 4) changed wording in this entry (the Skills paragraph no longer says that each row's model has the same words; the assets paragraph says which images were downloaded again on 2026-12-10 and that all twelve were on 2026-12-12; a bullet on the production shell's generation badges), in `docs/HERO_KITS.md` and the loader's comment on Bertha S3 (the evidence that a damage-taken increase reaches the bursts), in the QA record, and in two more comments of `wos_sim/loader.py` (the header of the Gen-17 rows, and Aiden's widget text, now quoted whole). The sixth (2026-12-12, after Round 5) changed wording in this entry (the Tests paragraph's account of the scraper tests; the army engine's status exception, stated on the row's per-trigger value in the Eleanor S2 bullet and in this paragraph's account of the third round, where it said "stored and per-trigger values"; Blanchette S3's words in the Eleanor S3 bullet; what the template's other encodings would do, in the Bertha S3 bullet; why Bertha S2's damage clause does not take the form of Sonya S2's Attack rows; a bullet on the lab engine's note on Dominic S1), in `CONTEXT_INDEX.md` (the QA record's read cost), in the QA record, and in three comments of `wos_sim/loader.py` (the header of the Gen-17 rows now names the Gen-17 texts; Bertha S3's template is no longer in quotation marks; Eleanor S2's comment states the status exception on the per-trigger value), and renamed the first test of `test_fetch_hero_skill_assets.py`, whose name said more than it checks (its body is unchanged). The seventh (2026-12-12 and 2026-12-13, after Round 6) changed wording in this entry (Bertha S2's bullet gives what the census of Round 3 found, where it spoke of the older texts that add damage on an attack or strike count, and names Ahmose S1, whose count of attacks the census's words miss; the Tests paragraph's account of the asset tests: the three portraits, not the twelve images, are checked against their manifest, and the three heroes' entries in `hero_generations.json` are named; this paragraph's account of the third round gives that round's wording of the army engine's status exception and no longer says that it made the Eleanor S2 passages exact), in `CONTEXT_INDEX.md` (the QA record's size), in the QA record, and in one comment of `wos_sim/loader.py` (Molly S2's quote keeps the "+ " before its ladder). Every edit made after the gate run to the three changed non-test code files was kept as its old and new text and checked (`docs/GEN17_QA_GATE.md`): undone, the edits to `wos_sim/loader.py` and `wos_sim/skill_source_audit.py` leave the same syntax trees, so they change comment lines only, and the one to `wos_sim/formula_research/lab_engine/heroes.py` leaves the same tree shape with one string different, the note; with all of them undone, each of the three files has as many lines added or changed against HEAD as the gate run's coverage count found (223, 46 and 22, of which 68, 28 and 5 carry code). No test reads the documents. On the final tree the two Gen-17 engine test classes, the three new test files, the front-end's style guard, the lab wording-family tests and the Gen-17 tests of `test_server.py` and `test_validate.py` were run again and pass. The whole suite, the back-test and the regression run were not repeated after those corrections: emulator sessions were live on the machine, and heavy test runs are held while one is (`docs/GEN17_QA_GATE.md`).

**Docs.** `GAME_RULES.md` section 6 per-generation table (g17 row), `TOOLS.md` (the recipe note and the audit's line in the command table), `docs/UX_START_JOURNEY_SPEC.md` picker options, `docs/HERO_KITS.md` (Aiden, Bertha, Eleanor), `docs/PROC_CATALOG.md` (six rows: Aiden S1 and Eleanor S2 in the chance table, the other four in the cadence table), `CONTEXT_INDEX.md` (with stale trap 16), `docs/GEN16_AUDIT.md` (a dated note in row J13: the alias table it names is gone), `.claude/skills/wos-hero-identifier/SKILL.md`, a dated banner in `ENGINE_REBUILD/QA_REPORT.md` (no engine change, verdict unchanged, Dominic S2's inert row and the class rule of the lab that the army engine does not apply), and the QA gate record `docs/GEN17_QA_GATE.md`.

## 2026-10-20 -- Tiers above T10 fight on the T10 base and the MEASURED tier step, in both engines (round 3 of the gap tests); Wayne copies confirmed additive in production; round-3 labels in the lab engine

**What the lab measured (2026-10-17 / 19; `wos_sim/data/experiments/Lab tests for the eight open gaps/` B00032-B00049;
analysis `wos_sim/formula_research/gap_tests_round3_*.py`, each result checked by two independent verifiers; rules
`GAME_RULES.md` §6v "Round 3 of the gap tests"; register rows 32-39).** Every tier above T10 adds about ×1.17-1.18 to
how hard a troop hits AND to how hard it is to kill, in all three classes, where the displayed base stats (`troop_catalog`:
the T11 Fire Crystal ladder, T12 = T11 + 3 on every stat) promise ×1.19-1.36. The one table both engines read is
`wos_sim/tier_steps.py` (Infantry dealers MEASURED on 1C; the other ten cells SUPPORTED: the Marksman / Lancer cells rest
on the lab engine's pooling rule C, the Infantry victim cells on Crystal Shield's small block; the alternative readings
are recorded beside each value, and `tier_steps.CONDITION` names the two settling battles, tests 12 and 13 of
`EXPERIMENT_GAP_TESTS_2026-10-12.md` version 12).

**Lab engine (`lab_engine/`, 91832d0).** `Options.beyond_table` defaults to `"measured_steps"`: a stack above T10 takes
the T10 base of its class and Fire Crystal level (`adapters.eff_above_table`), G_w(T) = G_w(10) / the dealer factor and
G_l(T) = G_l(10) × the victim factor (`cells._step_cell`; statuses `measured_step` / `supported_step`, a SUPPORTED cell
raises a flag, never an abstain); `"refuse"` and `"t10_standin"` stay as branches. Synthetic clocks reproduce every
table ratio within 0.2 %; the 1C and 1G replays reproduce the measured STEPS (×1.172 / ×1.183 and ×1.179 / ×1.175) while
the absolute T10 clocks stay off (1C ×1.15 fast, 1G ×2.1 slow: the T10 cells themselves, not the steps). Scoreboard
[11c] on the 13 real battles: 5 of 13 called before and after. Labels only: Mia over three classes (8D-R ×1.328, 6-8 σ
above the three-class coverage, reproduced by the engine only through rule C's side-size term sqrt(14/13): CONFOUNDED,
OPEN, the settling battle = the standard garrison plus one Lancer with no joiner hero); Wayne copies additive by level,
levels OPEN until two skill pages are read; rule C's normalisation OPEN; Gatot shield form MEASURED, size SUPPORTED
(0.41-0.45 at level 2, 0.50 at level 3), growth OPEN; Crystal Gunpowder's re-roll on Volley disfavoured (2.9 σ), p
unchanged. **Gatot S1** (Infantry Defense +x %) is MEASURED to sit OUTSIDE the panel (the hero block raises Attack and
Defense by the same points), but applying it on the lab's full path moves every Gatot-led MuellerAlpaca replay away from
its report (the frozen stage-6 cells were solved on Gatot-led instruments, so S1 is already inside them): the default
keeps S1 absorbed (ADOPTED, `kits.py` rule, `heroes.GATOT_S1`); `adapters(..., gatot_s1=True)` is the branch (1C-1 clock
×1.30 at level 5).

**Production engine (5ef49a3, b10935b).** `construct.tier_base` gives every tier above T10 (half tiers included) the T10
base of its Fire Crystal level; `troop_catalog.held_tier_power` holds the tier-power divisor at T10 (unheld it read 73 at
T10.5 and 80 at T11 / T11.5 / T12; TIER_POWER[12] = 178 was never reached); `pvp_turn_engine._damage_for` (the one seam
of every normal, troop-skill and hero-skill packet) multiplies each hit by the dealer's step and divides by the struck
stack's step (`_tier_step`); `winprob._eff_index` follows. Tiers at or below T10 are byte-identical. Wayne skill 1:
TRACED, each joiner copy is its own all-direct-damage skill def firing its own packets at turns 4, 8, ... and never
enters the `_status_key` merge, so copies already ADD (2× / 3×, now pinned by tests); the scout's "one shared status"
reading was wrong. Gatot S1 is applied on top of the panel (`_passive_mods` → `_apply_row_to_mods`), checked by a test.
`test_api.test_amanda_omar_final_panel_general_path_no_longer_inverts_winner` is report-only (CLAUDE.md rule 2: a Type-2
real battle; the engine now gives 0.01 where the lock wanted > 0.95).

**The 13 real battles (report only; the real winner's share of 200 runs / the displayed win %), before → after:**
T12_01 95.5 → 80.5 / 50.0; T12_02 100 → 91.5 / 57.4 → 54.4; T12_03 25 → 8 / 33.8 → 30.9; T12_04 0 → 1 / 50.0; T12_05 0 →
0 / 57.4 (IMPOSSIBLE); RAW_01 33.5 → 33.5 / 50.0; RAW_02 78.5 → 80.5 / 63.2; RAW_03 0 → 0.5 / 20.6 → 20.9 (CONFIDENT-WRONG
stays); RAW_04 3 → 8.5 / 51.5; RAW_05 0 → 0.5 / 57.4; RAW_06 100 → 97.5 / 50.0; RAW_07 59 → 72.5 / 57.4; RAW_08 92.5 →
83.5 / 54.4 → 51.5. IMPOSSIBLE battles 4 → 1. Coin-flip flags unchanged.

**Known gaps left (recorded, not changed).** Production applies Wayne at 0.15 of an attack per firing (the catalog's
100 % × the fitted `K_skill` 0.15) where the lab measured about 0.80 for a level-4 copy; `winprob._fold_amount` still
credits Wayne copies once while the engine adds them; `kernel._strength_index` (the static part of the near-even probe
behind the coin-flip flag) does not carry the tier steps (CLAUDE.md rule 4 territory); the tier steps were measured at
Fire Crystal 10 and are applied at every Fire Crystal level (ASSUMED); production joiners carry no skill level, so every
Wayne copy is catalog level 5.

**Gates on the merged tree (77c2a16).** `py -m wos_sim.backtest` PASS, ratchet 39 / 39, 0 improved, 0 dropped;
`py -m wos_sim.regression` ALL GREEN (report line A1:A A2:A A3:D A4:D A5:A); `stage6_validate` byte-identical (11 PASS,
the standing D6 / W6 FAILs); the new and updated test files 103 passed; full `py -m pytest -q` 1579 passed, 7 skipped, 21 xfailed, 400
subtests.

## 2026-10-18 -- Production engine: four measured rules (no role term; the Gatot / Elif shield has no stat effect at army size; the 1,500-turn cap goes to the defender; Mia / Flora curse the struck class for the rest of the turn)

**The production army engine changed** (`wos_sim/pvp_turn_engine.py`, engine `turn`, reached through
`wos_sim/predictor/api.py`). Owner approval 2026-10-18: "Yes make the production changes now". Each rule is MEASURED in
the lab (register `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 30, 10, 28 and 7; `GAME_RULES.md` section 6v
"The gap tests of 2026-10-17"); no fitted number is added. Unchanged: the workbook and catalog data, the deterministic
router and its Gatot kit, the lab engine, the coin-flip labels, the honesty badges and the win % display logic. Not
deployed.

1. **No role term** (row 30). `TURN_PARAMS["def_k"]` = 0.45 (the defender fired at 0.45 of the attacker's scale; fitted
   2026-07-08 to the A4 lock, never measured) is deleted, and the turn loop no longer reads it: both sides fire at one
   scale. Measured: the role swap 2-1 / 2-2 (B00012 / B00014, Type 1, in the corpus) gives identical casualties in both
   roles. `def_ed` (a defender-only exponent) stays, inert at 1.0. Other readers of a `def_k` are off the production
   path and untouched: the legacy general engine (`pvp_engine.py`, `proc.py`, `kernel.DEFAULT_PVP_PARAMS`), the old
   calibration scripts and research scripts under `docs/` and `wos_sim/formula_research/` (a `def_k` they pass to the
   turn engine is now ignored).
2. **Gatot S2 and Elif S3 have no stat effect on the army path** (row 10). The catalog codes both shields ("protection
   equal to Attack x 6-30 % each time they attack, for 1 turn") as Infantry Defense +30 %. Measured 2026-10-17 (3A / 3B
   / 3C = B00015 / B00016 / B00018: 607 / 502 / 304 turns): a fixed absorb once per turn for the whole class that does
   not grow with the shielded side's troop count, about 0.47 T1 Infantry a turn at Gatot level 2 -- negligible at army
   size. `SHIELD_SKILLS` / `_army_shield` in `skill_defs_from_matchup` (the army engine's own skill handling): no Defense
   bonus and no absorb; the two skills keep their trigger cadence (`SkillDef.cadence_rows`) and their telemetry. Gatot S1
   (+30 % Infantry Defense) and S3 (enemy Attack -25 %) are unchanged. The display fold (`winprob._joiner_mults`) reads
   the same skill definitions, so it no longer credits the +30 % either (no winprob code changed).
3. **The 1,500-turn cap** (row 28). `CAP_TURNS` = 1500 is `simulate_turns`' default (was 4,000), and a battle with both
   sides alive at the end of the last turn goes to the DEFENDER (was: the side with more troops left). Measured: B00007,
   B00021. A side wiped on turn 1,500 is not capped. Downstream nothing else was needed: the army engine has no "no
   winner" result at the cap -- the capped run is a record with winner "D", which `api.predict`, `summary` and `winprob`
   already count as the defender's win ("mutual", both sides wiped, is unchanged). No real battle and no lab row reaches
   the cap: the back-test is byte-identical through this step.
4. **Mia S1 and Flora S1 are target curses** (row 7), no longer the per-attack guardrail's "+x on the rolling class's
   normal attack, bursts untouched". `TARGET_CURSE_SKILLS`, `_curse_covered`, `_apply_target_curses`,
   `_Mods.add_curse` / `curse_factor`, read in `_damage_for`: every attacking class rolls p once per turn (the existing
   CRN rolls, unchanged); a class that rolled curses the struck class (Mia: the enemy front; Flora: the enemy classes her
   rows name) for the rest of the turn; every hit on it that turn by that class and by every class attacking after it
   (normal attack, extra attacks, troop and hero skill packets) is x(1 + x), once -- copies and several rolling classes
   share one curse; a class that does not attack this turn (paused, dead) makes no roll. Labels: the form MEASURED (M06 /
   M07), the cross-class coverage SUPPORTED (8A = B00024: bursts x1.226, clock x1.242, against x1.225), the own-class
   reading (x1.15) rejected; the attack order Infantry -> Lancer -> Marksman ASSUMED; Flora ADOPTED by wording; the size
   is the catalog's level-5 row (the army engine has no skill levels). Reference implementation:
   `wos_sim/formula_research/lab_engine/heroes.py`.

**Display gap recorded (not changed):** the win % fold still credits Flora S1 at the old expectation (every class
x(1 + 0.5 u), u = 1 - 0.5^k for k copies), while the engine's average over the three classes is now higher (one copy:
x1.354 against x1.25; two: x1.445 against x1.375). Mia S1's target row was already outside the fold. Changing the fold is
a winprob decision for the owner.

**Gates.**
- `py -m wos_sim.backtest`: **PASS** after every step; ratchet 39 of 39; 39 of 219 scored corpus rows reproduced (unchanged).
  Misses on the winner among the rows the army engine answers: 47 before, 43 after rule 1, 46 after rule 2 (small lab
  battles where a Gatot shield matters; all were already not reproduced), 46 after rules 3 and 4.
- `py -m wos_sim.regression`: ALL GREEN. Check 12 (the attacker must win the real anchors A1-A4) is REPORT ONLY now (see
  below); it prints A1 A/6, A2 A/13, A3 D/21, A4 D/11, A5 A/12 (before: A1 A/8, A2 A/13, A3 A/20, A4 A/21, A5 A/12; the
  real winners are the attacker for A1-A4, the defender for A5).
- `py -m pytest -q`: 1,532 passed, 8 skipped, 21 xfailed (before: 1,515 passed, 8 skipped, 21 xfailed; the 17 new tests
  are `wos_sim/predictor/tests/test_measured_rules_2026_10_18.py`).
- `py -m pytest wos_sim/formula_research -q -k lab_engine`: 217 passed, 1 skipped (the lab engine is unchanged).

**The 13 real army battles** (`py -m wos_sim.backtest` section 3; Type 2, report only, 200 runs each). Each cell is the
real winner's share of the runs, in percent; each column adds one rule to the one before it.

| Battle | Real winner | Before | 1. no role term | 2. + shields | 3. + cap | 4. + curses (now) |
|---|---|---|---|---|---|---|
| T12_01 | own | 100.0 | 98.0 | 95.5 | 95.5 | 95.5 |
| T12_02 | own | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| T12_03 | own | 100.0 | 6.0 | 6.0 | 6.0 | 25.0 |
| T12_04 | own | 100.0 | 1.0 | 1.0 | 1.0 | 0.0 |
| T12_05 | enemy | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| RAW_01 | enemy | 0.0 | 33.5 | 33.5 | 33.5 | 33.5 |
| RAW_02 | own | 100.0 | 90.5 | 90.5 | 90.5 | 78.5 |
| RAW_03 | own | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| RAW_04 | enemy | 100.0 | 1.0 | 1.0 | 1.0 | 3.0 |
| RAW_05 | enemy | 99.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| RAW_06 | own | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| RAW_07 | own | 0.0 | 59.0 | 59.0 | 59.0 | 59.0 |
| RAW_08 | own | 100.0 | 92.5 | 92.5 | 92.5 | 92.5 |

Notes:
- IMPOSSIBLE (the real winner wins none of the 200 runs). Before: T12_05, RAW_01, RAW_03, RAW_07 (the real winner wins
  at least once in 9 of 13). After rule 1, 2 and 3: T12_05, RAW_03, RAW_05 (10 of 13). Now: T12_04, T12_05, RAW_03,
  RAW_05 (9 of 13).
- The real winner wins most of the runs in 9 of 13 before and in 6 of 13 now (T12_01, T12_02, RAW_02, RAW_06, RAW_07,
  RAW_08).
- The displayed win % (own side) moves only with rule 1: T12_01 69.1 -> 50.0, T12_02 75.0 -> 57.4, T12_03 57.4 -> 33.8,
  T12_04 72.1 -> 50.0, T12_05 75.0 -> 57.4, RAW_01 57.4 -> 50.0, RAW_02 75.0 -> 63.2, RAW_03 0.0 -> 20.6, RAW_04 27.9 ->
  51.5, RAW_05 36.8 -> 57.4, RAW_06 66.2 -> 50.0, RAW_07 33.8 -> 57.4, RAW_08 72.1 -> 54.4. Every battle but RAW_03 is
  flagged a coin flip before and after; the one confident wrong headline is RAW_03 (0.000 before, 0.206 now).
- Median turns of the runs the real winner wins, before -> now: T12_01 8 -> 7, T12_02 13 -> 11, T12_03 20 -> 18, RAW_01
  none -> 12, RAW_02 8 -> 8, RAW_04 22 -> 20, RAW_06 10 -> 10, RAW_07 none -> 16, RAW_08 13 -> 13 (T12_04 19 -> none,
  RAW_05 23 -> none).
- Section 4 of the back-test (the four controlled composition matchups, report only), engine survivors before -> now
  against the real ones: mirror 58.4 -> 7.6 (real 30.2), Infantry over Lancers 49.9 -> 0.0 (45.4), Infantry under
  Marksmen 55.5 -> 1.0 (4.9), Lancers over Marksmen 72.0 -> 37.9 (42.0).
- None of these numbers is a calibration target (CLAUDE.md rule 2).

**Tests.**
- New: `wos_sim/predictor/tests/test_measured_rules_2026_10_18.py` (17): no `def_k`, a perfect mirror and a role swap
  lose the same troops; the shields keep their cadence with no stat row, Gatot's Infantry Defense pile is S1's +30 % and
  the display fold the same, Elif S3 counts its triggers; the cap (both alive -> the defender, a wipe on turn 1,500 is not
  capped, the batch records and the forecast count it as the defender's win); the curse at Mia level 3 (p 0.5, x 0.30): a
  lone class x1.15, Infantry then Marksmen -> the Marksmen x1.225, three classes x1.2625, exact over the roll outcomes,
  the coverage cases, a paused class makes no roll, the product with another damage-taken factor, copies share one
  curse, Flora's three classes, the catalog sweep, and an end-to-end run with the real CRN rolls (x1.225 / x1.15 within 4
  standard deviations over 1,500 turns).
- Converted to report only: `wos_sim/regression.py` check 12 -- it failed only because it locked the winners of the
  real anchors A1-A4 (Type 2 real battles; A3 and A4 now go to the defender); CLAUDE.md rule 2 (2026-10-02) makes real
  battles report-only. A loading error of the anchor data still fails.
- Updated because they pinned the replaced behaviour or numbers recorded from the old engine:
  `test_per_attack_effects.py` (Mia / Flora now pin the curse; the duplicate-copy test reads the coverage; the no-change
  fingerprints re-recorded with the reason; the Flora display test now pins the fold, the engine's new expectation and
  the gap), `test_stat_skill_piles.py` (`_HEAD_BATTLES` re-recorded: rule 1 is the only rule those lineups reach),
  `test_modifier_stacking.py` (the frozen legacy hold 0.96 -> 1.00; the legacy-against-dt_multiplicative check compares
  the garrison's own losses, 27 % against 59 %, since both modes now hold every run) and `test_pvp_turn_engine.py` (the
  runtime tests that silenced the defender with `def_k: 0.0` now give it no Attack).

**Docs.** Register rows 7, 10, 28, 30 ("Production engine" column) and section C; `STAGE8R_DESIGN.md` section 1a (F2
removed from production) with notes on M5 and A1. Left as they were (rule 4, or off the production path): the honesty
caveat's CSS comment in `prototype/index.html` that still names "the def_k attacker-bias fudge", `kernel.engine_meta`'s
turn-engine note ("winner correct on all four" anchors; `api.predict` replaces it with its own note) and the opt-in
`army_router.py` docstring.

## 2026-10-18 -- round 2 of the gap tests recorded (T11 / T12 Marksmen toughness, T12 Marksmen as dealers, Starfire's build-up in a normal attack); labels only

**No engine arithmetic changed** (labels in `lab_engine/troops.py` -- Starfire ADOPTED -> SUPPORTED -- and the
record-only note in `lab_engine/cells.py`). Data: `wos_sim/data/experiments/Lab tests for the eight open gaps/`
B00027-B00031 (Codex OCR, 2026-10-18); analysis `wos_sim/formula_research/gap_tests_round2_analysis.py`; rules
`GAME_RULES.md` 6v "Round 2 of the gap tests"; register rows 32-34 and section D. Owner answers of 2026-10-18: Müller's
and Alpaca's T1 Infantry have the standard base stats (the FC1 badge changes nothing at T1); Mr Garvey has no timed
boost (his widgets only), so the 9 -> 10 October jump is recorded as that night's permanent upgrade.

## 2026-10-17 -- Mia's curse covers the struck class for the rest of the turn (cross-class); troop-proc streams measured; the Gatot shield's form measured, its size open; Wayne copies contradicted; Sonya's pile base no longer a pet number (the gap tests of 2026-10-17); lab_engine only

**lab_engine only (`heroes.py`, `engine.py`, `troops.py`, `cells.py`, `battle.py`, `bridge.py`); the catalog, the army
engine, `wos_sim/predictor/`, the router, the gate and its baseline are unchanged; no fitted number is added.**
Measurements: `GAME_RULES.md` §6v "The gap tests of 2026-10-17"; data `wos_sim/data/experiments/Lab tests for the eight
open gaps/` (B00002-B00026, eb21c4f); register `ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 6, 7, 10, 13, 14,
19 (updated) and 23-31 (new). Design: `STAGE8R_DESIGN.md` v2.9. Owner confirmations (2026-10-17, in chat): test 4 (the 10
% Lethality item, B00019) was fought with both Wayne L4 joiners still in Mr Garvey's encampment; TaMouThee's Mia is level
3 ("Bad Luck Streak Lv. 3": 50 %, +30 %).

- **Mia S1 / Flora S1: cross-class coverage is the default** (register row 7): a class whose attack rolled the curse
  curses the struck class for the REST of the turn -- every later hit on it that turn, by that class and by every friendly
  class attacking after it, × (1 + x), once (`heroes.curse_covered`, `CURSE_COVERAGES`, `_add_curse` now gets the
  coverage and the classes that attack this turn; `Channels(curse_coverage=)`, `Options.curse_coverage`; `channel_of`'s
  label, `_rules_curse`, `TARGET_CURSES[...]["coverage"]`, `CHANCE_FACE_VALUE_OPEN` and the docstrings rewritten). The
  2026-10-10 reading (the rolling class's own hits only) stays as the branch `curse_coverage="own_class"`. Labels: the
  coverage SUPPORTED for Mia by 8A (B00024 against S0 B00003: turns ×1.242, Aisling S3 kills per firing ×1.226, against
  ×1.224 / ×1.225 within 1.9 σ; own-class ×1.15 rejected: 4 σ on the bursts, about 8 σ on the clock), ADOPTED by
  wording for Flora; the order of the attacks inside a turn (Infantry → Lancer → Marksman: the army engine's ORDER =
  `engine.CLASS_ORDER`) ASSUMED -- GAME_RULES §4 measures the absorption order only, its comment in `engine.py` now says
  so; the 9 October ×1.18 (M06 / M07, the attacker's Gatot on) fits neither coverage: OPEN, never fitted. Copies still
  share one status.
- **Troop-proc streams MEASURED** (register row 26): checked in code first -- `TroopLayer.begin_turn` rolls Volley and
  Crystal Gunpowder once per CLASS per turn (Volley's second event re-rolls Gunpowder) and `received` rolls Crystal Shield
  once per dealer-class event; `troops.STREAMS` Volley / Crystal Gunpowder / Crystal Shield → MEASURED with the 2026-10-17
  counts (TROOP_SKILL_COUNTERS.csv): Volley 0.075-0.105 and Gunpowder II 0.25-0.29 a turn with five or ten Marksmen,
  Crystal Shield II 0.37-0.40 a turn on three or one Infantry; every count of the 15 battles with a turn count within 3 σ
  of the catalog's p (largest B00004's Crystal Shield z +2.1; pooled Crystal Shield z +0.5, Volley -0.5, Gunpowder -1.7
  with Volley's re-roll / -0.8 without), so no p is flagged or changed. Magnitude note, no engine change: each Gunpowder
  proc's Kills row is 1.02-1.05 × Aisling S3's kills per firing (1.20 or more at face value if the row credits the +50 %
  alone): OPEN. Crystal Lance and Incandescent Field unchanged.
- **The Gatot shield** (register row 10): its form MEASURED again on 3A / 3B / 3C (B00015 / B00016 / B00018: 607 / 502 /
  304 turns) -- a flat absorb once per turn for the whole shielded class, independent of the troop count, about 0.47 T1
  Infantry a turn at Mueller's L2. Bounded investigation (about an hour, report only): the text's "Attack × 12 %" does
  not give that absorb in the engine's units -- the law fixes only A·L / (D·H), and the Crystal Shield conversion turns
  12 % of Mueller's Infantry Attack 5.91 into 0.00003 of a troop per turn against the ten T5 Marksmen, 1/18,000 of the
  measured absorb -- so no absorb is implemented: the abstain and the flag name `gatot_shield_mechanism_unknown` stay;
  `engine.py` (module docstring, `Options.gatot_budget`, `_gatot_setup`, the two naive-race rule sources), `battle.py`,
  `bridge.py`, `heroes.FROZEN_CAPTAINS["gatot"]` and the extra-attack shield rule now read "a flat absorb once per turn for
  the whole shielded class, size law OPEN".
- **Wayne copies** (register row 6): the engine keeps two copies additive (ASSUMED); `EXTRA_ATTACK_SKILLS["copies"]` now
  says CONTRADICTED by both measurements (the second copy adds 0.75 of the first on M08, 0.725 on 8C: B00026 against
  B00025 and S0, (231/178 − 1) / (231/197 − 1) = 1.725); mechanism OPEN, never fitted.
- **Sonya S1's pile** (register rows 13, 14, 24): code, field names and mechanism unchanged; p is now "the pile's base on
  that day (identity OPEN)": the 10 → 17 October step of the same +53.3 Marksman Lethality and Health points moved the
  standard battle exactly as the panel predicts (turns ×1.078, bursts ×1.082, panel ×1.0785), while the 9 → 10 October
  step ran turns ×1.518 / bursts ×1.896, beyond the panel ×1.357 on the normal hits and ×1.747 on the bursts (bursts over
  normal ×1.287; Aisling S3 level 4 → 5 would give ×1.25). Texts: `PET_FED_DAMAGE_ROWS`, the FAMILY 7 comment, the module
  docstring, `SideSpec`, `channel_of`'s label, `_rules_pet`, `_rules_pet_components`; the flag is now "pile base unknown:
  Sonya S1 upper bound x(1 + x); unvalidated" (was "pet component unknown: ...") and the declared-p rule "the pet-fed pile
  holds the declared base p = ...".
- **Recorded, no code change:** the 1,500-turn cap (B00007, B00021) in the cap rule's source and `CAP_TURNS`' comment; no
  role term (Type 1 B00012 / B00014; the engine keeps 253 where Mueller keeps 164, OPEN) in the engine's docstring; the
  product law at whale panels (B00021 / B00007: 0.611 = the panels' A·L ratio) at `cells.t_unit`; T11 / T12 dealers
  (whale FC10 Infantry 2.997 / 3.514 / 4.156 kills a turn: T11 / T10 1.172 against 1.1875, T12 / T11 1.183 against 1.351;
  FC7 Marksmen T11 / T10 1.235 clock, 1.167 bursts against 1.186) beside the beyond-table option in `cells.py`, not wired;
  the buff item (a whole-stat factor on the turn count too) at the special pile's label. CONTRADICTION recorded (register
  section D, `CONTEXT_INDEX.md` stale trap 12): `troop_catalog.troop_base_stats` (T12 = T11 + 3) over-promises T12's
  damage by about 1.14 for anything that uses it at T12, the production engine included; nothing changed.
- **Tests:** `test_lab_engine_mia_curse.py` rewritten for the default (8 tests, +2: the exact expected factor -- two
  classes ×1.225 on the Marksmen, three ×1.2625 / ×1.225 / ×1.15, the branch ×1.15 for every class -- and the 8A replay,
  Mia read from the folder's JOINERS.csv at level 3, printed beside the observed, no assertion on the observed; the
  coverage cases; M06 / M07 over 40 seeds now centred on ×1.225: M07 ×1.2245, M06 ×1.4718 against the observed 1.181 /
  1.419). Updated: `test_lab_engine_more_joiners.py` (the Mia rules, Wayne's CONTRADICTED copies text, the Sonya flag),
  `test_lab_engine_joiner_controls.py` and `test_lab_engine_extra_damage.py` (the Sonya flag and rules),
  `test_lab_engine.py` (a docstring). 8A replay (40 seeds): engine ×1.2270 bursts / ×1.2226 clock (own-class branch
  ×1.1501 / ×1.1495) against the observed ×1.2262 / ×1.2419.
- **Gates** (baseline: the same commands on the unchanged worktree at 4140c1e): `py -m wos_sim.backtest` PASS, ratchet
  39/39, output byte-identical; `py -m wos_sim.regression` ALL GREEN, byte-identical;
  `py -m wos_sim.formula_research.stage6_validate` byte-identical (exit 1: 11 PASS and the standing D6 / W6 FAILs);
  `py -m wos_sim.formula_research.stage8r_scoreboard` (the module form: `py wos_sim/formula_research/stage8r_scoreboard.py`
  stops on `ModuleNotFoundError: wos_sim`) sections [1]-[10] identical but [9b]'s printed Gatot reason; [11c] still calls
  5 of 13 real battles (2 of 13 median turns in the clock band) -- only the six with a Mia or Flora captain move: T12_03
  47 → 49 of 50 runs, T12_04 3 → 1, RAW_02 49 → 45, T12_05 / RAW_04 / RAW_05 unchanged at 0 / 7 / 0 (with
  `curse_coverage="own_class"` all six return exactly to the old counts); every `test_lab_engine_*.py` 217 passed, 1
  skipped (215 + 1 before); `py -m pytest -q` 1515 passed, 8 skipped, 21 xfailed (`wos_sim/data/avatars/manifest.json`
  restored after the run).
- **Literal audit:** no new numeric constant in lab_engine: the coverage is an index into the attack order
  (`pte.ORDER`); the 8A / M-series numbers live in texts and in the tests (the observed values are printed, never asserted);
  the probe numbers (0.47, 1/18,000) are in texts only.
- **ASSUMED / OPEN:** the order of the attacks inside a turn (the Lancers' place untested: round 2, 8D); the 9 October
  ×1.18 (not tested further: a fully blocked class happens only in the small lab set-up); the Gatot shield's size law;
  Wayne copies' mechanism; what Sonya's pile base is and the 9 → 10 October jump (the boost-list check in the round-2
  sheet, `EXPERIMENT_GAP_TESTS_2026-10-12.md` version 10); the Gunpowder
  Kills-row magnitude; T12's toughness and the tier law above T10 (round 2: 1A battle 2, 1D redone).

## 2026-10-11 -- Sonya S1 is a pet-fed pile; the Gatot shield is a flat absorb; widgets confirmed; class-tied skills need troops of that class (the joiner controls of 2026-10-10); lab_engine only

**lab_engine only (`heroes.py`, `engine.py`, `battle.py` docstring); the catalog, the army engine, the router, the gate and
its baseline are unchanged.** Measurements: `GAME_RULES.md` §6v, the blocks dated 2026-10-10; data
`TestE_Hendrik_2026-10-10/` (E02 / E03) and `Joiner_Controls_2026-10-10/` (C01-C06, cfe4dcf); register
`ENGINE_REBUILD/LAB_FINDINGS_REGISTER_2026-10.md` rows 10, 13, 15, 22. Design: `STAGE8R_DESIGN.md` v2.8.

- **Sonya S1 "increasing Damage by X %" is the PET-FED pile** (`heroes.PET_FED_DAMAGE_ROWS`, FAMILY 7; register row 13):
  her points add into a per-(side, class) pile that holds one component p of the captain's pet Lethality bonus, so the
  class's damage is × (1 + p + Σ) / (1 + p) on the normal hit, an extra attack and every packet of the class (the
  Kills-row bursts, through the credit rule) -- `LabMods.pet_inc` / `add_pet`, `Channels.pet_fed` / `pet_component` /
  `has_pet_fed`, applied in `engine._Direction._channel_inc`, `_channel_packets`, `_redirects` and `_troop_inc` (an exact
  Fraction, exactly 1 without a row, so every other battle runs as before). p is a declared input,
  `SideSpec.pet_component` ({class name: Fraction}, default None); a deployed class without one is read at p = 0 (the
  face value, an UPPER bound), ASSUMED and flagged "pet component unknown: Sonya S1 upper bound x(1 + 0.2);
  unvalidated". A captain's and a joiner's rows land in one pile. Readings A (the damage-dealt pile) and B (the
  extra-damage pile, 3791ac4 .. 2026-10-10) REJECTED: Sonya S1 leaves `EXTRA_DAMAGE_ROWS`, `MEASURED_LIFTS` and
  `WORDING_LEFT`. Labels: the reading SUPPORTED (one p per day fits every Sonya clock: 0.075 on 10-09, about 0.60 on
  10-10), captain = joiner MEASURED (C06 = C01), on the bursts / extra attacks / Volley / Ambusher ASSUMED; OPEN: which
  component of the pet bonus the pile is, and the burst's ~4 % lag under the clock (never fitted).
- **The Gatot shield is a flat per-turn absorb** (register row 10; design 4.4, 4.11, the v2.4 row, T9d closed): Test E
  gives clock = burst = ×1.2029 with no shield on the dying side. The engine keeps the abstain and the flag's name
  (`gatot_shield_mechanism_unknown`); its wording in `engine.py` (docstrings, `Options.gatot_budget`, the two naive-race
  rule sources), `battle.py` and `heroes.FROZEN_CAPTAINS["gatot"]` now reads "flat per-turn absorb, magnitude
  unmeasured"; no absorb is applied (the magnitude: the Gatot shield ladder, c41b128).
- **Widgets** (register row 15): no code change -- a Lethality widget on a side whose panel is not final equals, exactly,
  the panel that carries it (×(1 + w) on normal hits and bursts) and a hero Lethality row beside it multiplies (new
  exact test).
- **Class-tied skills need troops of that class** (register row 22; design 4.7 and the v2.8 change log): a non-passive
  skill whose own damage packet (`is_packet_row`: "her Lancers deal X % damage every 5 turns") or attack / strike counter
  ("every 2 attacks, Lancers ...") belongs to a class does not trigger and is not counted when its side deployed none of
  that class -- `heroes.tied_classes`, `CLASS_TIED_MEASURED`, `Channels.untied` checked first in `Channels._triggers`
  (the army engine's fallback to the captain's class slot is not taken; `pvp_turn_engine` unchanged). MEASURED: C06's
  Sonya S2 / S3 (0 and 0; the engine counted S3 37 times) and Gordon S1 (0 in seven Gordon-led reports with no
  Lancers); ADOPTED for the other tied skills. The reports delimit it: Gordon S2 ("increasing Lancer's Damage Dealt ...
  every 3 turns", no packet of its own) fires with no Lancers in 15 reports (2 to 95 triggers), so a turn-cadenced or
  chance buff is not tied; passive rows never trigger. The Type-1 corpus rows with a class-tied captain skill and none of
  its class are the seven Gordon S1 rows, which the army engine's strike counter already counted 0: nothing moves there.
  OPEN: a class wiped mid-battle (the engine keeps its reading).
- **Replays** (`test_lab_engine_joiner_controls.py`, from the folders' JSON; the shield-free one-direction run, p = 0.60
  declared on the Marksmen; ratios to E02, clock engine / observed, burst engine / observed): E03 1.2000 / 1.2029, 1.2000
  / 1.2029; C01 1.1263 / 1.1216, 1.1250 / 1.0836; C02 1.3525 / 1.3459, 1.3500 / 1.3088; C03 1.1000 / 1.1018, 1.1000 /
  1.0879; C04 1.2000 / 1.2029, 1.2000 / 1.2029; C05 1.5000 / 1.5000, 1.5000 / 1.5219; C06 1.7742 / 1.7660, 1.7720 /
  1.6986 -- every clock within 0.5 % (the brief's acceptance); the bursts are printed, never fitted. The 9 October Sonya
  battles at p = 0.075, information only (Gatot L2 attacker, its shield not modelled): G06 clock 1.4233 / 1.4407, burst
  1.4233 / 1.3695; M01 1.1480 / 1.1488, 1.1488 / 1.1532.
- **Tests:** new `test_lab_engine_joiner_controls.py` (14: the pet-fed pile synthetic and exact, the widget, the C01-C06
  replays, C06's Sonya S2 / S3 at 0 triggers -- a strict xfail until the class-tie rule --, a Lancer-tied cadence skill
  on a 5-0-5 side counting 0 and dealing nothing and, with one Lancer, floor(turns / 5), Gordon S2 not tied and Gordon S1
  at 0; the two class-tie tests fail when the rule is undone). Updated: `test_lab_engine_extra_damage.py`
  (Sonya outside the extra-damage pile; the member sweep splits "increasing Damage by" into FAMILY 7; G06 at the upper
  bound), `test_lab_engine_more_joiners.py` (the extra attack carries the pet-fed factor; M01 under p = 0.075, p unknown
  and the rejected readings A / B, printed), `test_lab_engine_wording_families.py` (FAMILY 7 pinned; the Fred S3 and Reina
  S3 lifts now use Sonya S2, the Lancers' remaining credited pile member), `test_lab_engine.py` (a docstring).
- **Gates** (baseline: the same commands on the unchanged worktree at 9da56a9; cfe4dcf, merged before the change, adds
  data and one `build_corpus` registration line only -- the Type-1 corpus and the collected test count, 989, unchanged):
  `py -m wos_sim.backtest` PASS, ratchet 39/39, output byte-identical; `py -m wos_sim.regression` ALL GREEN,
  byte-identical; `py -m wos_sim.formula_research.stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs);
  `stage8r_scoreboard.py --rows` [1]-[9], [10], [11] byte-identical, [9b] one printed line differs -- the
  `heroes.FROZEN_CAPTAINS["gatot"]` reason now reads "the Gatot shield is a flat per-turn absorb of unmeasured
  magnitude" (was "the Gatot shield mechanism is unknown"); no number moves (no Sonya in the corpus or the 13 real
  battles; the class-tie rule moves no line either -- rerun of every gate after it: identical to the above).
  `py -m pytest wos_sim` 975 passed, 8 skipped, 21 xfailed (960 / 8 / 21 before on this machine: + 14 the new file, + 1
  FAMILY 7's sweep; every edited test still passes).
- **Literal audit:** no new numeric constant in lab_engine -- the added code tokens are the Fraction identities of the
  pile's factor ((1 + p + Σ) / (1 + p), `Fraction(0)` / `Fraction(1)`), five `!= 1` skip checks in `engine.py`, a `> 0.0`
  sign check (as `extra_row`), tuple indices and a `slot[-1]` digit; the class-tie rule adds none (it reads the catalog's
  rows, cadence units and the deployed classes); the measured p values 0.075 and 0.60 live in the test file as declared
  inputs (`PET`), and C06's widget enters through its record's own panel.
- **ASSUMED / OPEN:** the pet-fed factor on bursts, extra attacks, Volley and the Ambusher (ASSUMED); the burst's ~4 % lag
  and the pile's identity inside the pet bonus (OPEN); p has no screen (an input; unknown = the upper bound, flagged);
  the class-tie rule ADOPTED for the tied skills no report read (Aisling S3, Hendrik S3, Reina S3, Nora S2, Viveca S2,
  Freya S2 ... when their class is absent) and OPEN for a class wiped mid-battle; Sonya S2 / S3 at level 5 in C06 (their
  levels unrecorded; they deal nothing); the Gatot shield's magnitude (OPEN); the Infantry's p in the C replays
  (undeclared: their share runs at the upper bound -- with p = 0.60 on them too C01 / C02 come within 0.07 %).

## 2026-10-10 (latest) -- the wording sweep: every hero row with a measured wording read the same way; lab_engine only

**lab_engine only (`heroes.py`; `engine.py` docstrings); the catalog (`loader.py`, the workbook), the army engine, the
router, the gate and its baseline are unchanged.** The owner's lab tests of 2026-10-07 .. 10-09 (`GAME_RULES.md` §6v;
ca7b7f8, 3791ac4, 4fcce0d, 2181a8b) settled how six skill WORDINGS behave; the sweep read every hero text
(`data/skill_display/hero_skills.json`) and every catalog row and reads each row of each family by the measured rule.
New: `heroes.lab_rows` (a skill's catalog rows as the lab reads them, one provenance note per re-encoding) and the
family tables `TARGET_DT_ROWS`, `DAMAGE_DEALT_REREAD`, `DAMAGE_DEALT_TO_CLASS`, `PROXY_REENCODED`, `NORMAL_ATTACK_ROWS`,
`STAT_CUT_MEASURED`, `WORDING_LEFT` (plus members added to `TARGET_CURSES`, `EXTRA_DAMAGE_ROWS`, `EXTRA_ATTACK_SKILLS`);
next-attack riders (`is_next_attack_rider`, `Channels._resolve_riders`, through `LabMods.add_curse`). Design:
`STAGE8R_DESIGN.md` v2.7 (the family table).

- **FAMILY 1, target damage-taken increases** -- the struck target's own product factor on every hit (normal, bursts,
  Kills-row credits), never merged into one additive pile (MEASURED: Gwen S1, Mia S1, Gwen × Mia). Re-read: **Flora S1**
  ("a 50% chance of increasing enemies' Damage Taken") from the army engine's per-attack guardrail (+x on the rolling
  class's normal attack, added into its damage-dealt pile, bursts untouched) to a TARGET CURSE (Mia S1's reading; copies
  one status, MEASURED for Flora); **Dominic S2**'s poisoned-target rider and **Flora S3** from the Normal channel to
  both; **Ahmose S3, Xura S2, Ligeia S2** ("the target's damage taken", "make their target take", "target damage
  received", 1 turn) from the enemy Infantry to the struck class; **Gwen S2** ("X % extra damage to the next attack from
  any source") and **Vulcanus S2** ("in the next attack", Skills → both) from a multiplier on the skill's OWN packet to a
  factor on the side's NEXT attack event (the next class in the attack order that turn, else the first class next turn:
  ASSUMED). Already the rule: Gwen S1, Fred S2, Mia S1, Ursar S3, Rufus S2's rider, Hank S3, Gordon S3.
- **FAMILY 2, damage-dealt increases** -- the damage-dealt pile, additive, both channels (MEASURED Jasser). Re-read:
  **Gordon S2** ("increasing Lancer's Damage Dealt by", 1 turn every 3) and **Flint S1** from damage PACKETS (the army
  duration rule) to the pile; **Dominic S2**'s Lancer "damage dealt per attack" row from INERT (it lasted "1 Attacks":
  never an active status, never a packet) to the pile on every Lancer attack; **Bradley S2 / Karol S2** ("Damage Dealt to
  Lancer / Infantry") from enemy damage-TAKEN factors (a product) to every friendly class's pile against that class
  (adding).
- **FAMILY 3, own-event extra damage** -- the extra-damage pile (3791ac4). The v2.4 sweep missed "additional", "more" and
  "for each attack": **Fred S3, Xura S2** (packets → Kills-row bursts in the pile, lifted by a credited member on their
  class); **Rufus S2** (the catalog's Marksman Attack +60 % proxy → a credited pile row: report_001 / 002 show it with no
  Kills value) and **Sonya S2** (Lancer Attack +100 % proxy → Attack +25 % for all three classes plus a credited +75 %
  Lancer pile row, the split taken from the catalog's own rows and a ladder of the text; credited, not a Kills row:
  ASSUMED).
- **FAMILY 4, "normal attack damage"** -- normal-only (MEASURED Reina S1): **Cara S2** from its Attack +30 % proxy (a stat:
  every hit and burst) to Damage Dealt +30 % on the NORMAL channel.
- **FAMILY 5, "an extra attack ... dealing X %"** -- the extra-attack packet (MEASURED Wayne S1): **Reina S3** from a
  Skills-channel chance packet to an extra attack on its 25 % roll per Lancer attack event; extra attacks on one class
  add (ASSUMED, M08's 1.75 × one copy flagged).
- **FAMILY 6, enemy stat cuts** -- one divisor: every catalog row with that wording (19 skills) was already on the
  divisor path; Hendrik S1's label ADOPTED → MEASURED (M02).
- **MISENCODED** keeps only the shields (Gatot S2, Elif S3) and Lloyd S2: the three "damage bonus coded as Attack"
  proxies keep their face-value size (owner, 2026-10-02) and take their wording's channel (the 2026-10-10 brief, stated
  for Cara S2; applied to Sonya S2 and Rufus S2 as the same decision -- an interpretation to confirm).
- **Left as they are** (`heroes.WORDING_LEFT`, a reason each): Sonya S1 (the two Sonya battles disagree; held for a
  deciding battle); Molly S2 (the owner rule of 2026-10-01, GAME_RULES §3: a per-attack damage proc, as Mia S2); Bahiti
  S2 (no catalog row); Wu Ming S3 (skill damage only); Hector S2 (a decaying boost); Renee S2 / S3 (marked targets);
  Viveca S2, Nora S2 (chance bursts), Flora S2 ("joint attacks", no cadence); Hendrik S3, Freya S2 (a Kills row in
  report_007), Hector S3, Sonya S3 (not "an extra attack"). Noted, no family: Flora S3's Marksman damage-dealt CUT stays
  Normal (Hank S3 / Gordon S3's same cut is Both).
- **Tests:** new `test_lab_engine_wording_families.py` (17): the catalog sweep pins each family by its wording over the
  skill texts (FAMILY 1 = exactly `TARGET_DT_ROWS`, every row both channels and of its kind; FAMILY 2 = every "damage
  dealt by" row read in the pile on both channels, or per target, or `WORDING_LEFT`; FAMILY 3 = exactly
  `EXTRA_DAMAGE_ROWS`; FAMILIES 4 / 5 = exactly `NORMAL_ATTACK_ROWS` / `EXTRA_ATTACK_SKILLS`; FAMILY 6 = every cut lands in
  the one divisor) and one synthetic test per family on exact Fractions: Flora S1 forced on lifts the normal hit and
  Aisling S3's credit × (1 + x), multiplies Gwen (the product), two copies = one; Gwen S2's rider lands on the next
  attack (turn 6, 11, ...) and not on its own burst, and on the next class that turn with two classes; Dominic S2 / Flora
  S3 on the skill channel, Ahmose S3 on the struck Lancers; Gordon S2 + Jasser add (× 11/5 on the normal hit and Gordon
  S1's burst), Flint S1 + Jasser add, Bradley S2 + Jasser add (× 1.20, not 1.25); Fred S3's burst lifted by a Sonya
  joiner, Rufus S2 in the Marksmen's pile with its rider; Sonya S2 = × 1.25 × 1.75; Cara S2 normal-only (burst exact);
  Reina S3 = (1 + P)(1 + X), no packet, adding with Wayne; Hendrik + Ligeia = one divisor (× 1.50). Each synthetic test
  fails when its family's re-encoding is undone (16 mutations checked). Updated: `test_lab_engine_extra_damage.py`
  (the member sweep reads "additional / more / for each attack" and the lab's rows; Reina S3 is an extra attack;
  Dominic S2's Lancer row is Both), `test_lab_engine_mia_curse.py` (Flora S1 is a target curse),
  `test_lab_engine_lethality_ladder.py` (the NORMAL-channel sweep on the lab's rows; Gordon S2 / Flint S1 listed as
  FAMILY 2 re-reads), `test_lab_engine_r2.py` (the packet example is Sonya S3; Gordon S2 alone gives the same clock as a
  pile row).
- **Gates (against a clean archive of 2181a8b):** `py -m wos_sim.backtest` PASS, ratchet 39/39, output byte-identical
  (the gate's path, `api.predict` → `lab_engine.bridge`, never reads the hero channels, so no ratchet row can move);
  `py -m wos_sim.regression` ALL GREEN, byte-identical; `py -m wos_sim.formula_research.stage6_validate` byte-identical
  (exit 1, the standing D6 / W6 FAILs); `stage8r_scoreboard.py --rows`: [1]-[8], [10], [11a], [11b] byte-identical.
  [9]: one line pair moves -- Alpaca_1v1_FC1T1LanvT1Lan_Gordonlvl64_Gordonlvl51 (both sides Gordon-led Lancers at the
  assumed level 5) R2 att t15 → t14 on both paths (observed t21: NOT REPRODUCED before and after, fails ['turns']; Gordon
  S2's engine trigger count 5 → 4 with the shorter battle): Gordon S2's +150 % now in the Lancers' damage-dealt pile on
  both channels, so it also lifts Gordon S1's burst on the shared turns. [9b]: "Vulcanus through the channels at LEVEL
  1": answers changed against the frozen folds 36 → 13, REPRODUCED 20 → 19 unchanged (the same Gatot-guard loss) -- 23
  NanoMart rows whose channel clock ran 1-5 turns behind the frozen fold now equal it (Vulcanus S2's "next attack"
  rider moved off the S2 packet onto the next attack); the level-5 line and every other [9b] line identical. [11c] (13
  real battles, R4 default: real winner of 50, median turn): T12_01 (Dominic S2, Cara S2) 4 → 8, t18 → t19; T12_02 (the
  same) 4 → 10, t58 → t65; T12_03 (Flora S1 / S3, Ligeia S2, Karol S2) 45 → 47, t41 → t36; T12_04 (Karol S2, Ligeia
  S2, Flora S1 / S3) 16 → 3, t18 → t15; T12_05 identical (no touched hero); RAW_01 (Karol S2, Rufus S2, Bradley S2) 36 →
  34, t49; RAW_02 (Fred S3, Rufus S2) 47 → 49, t12 → t11; RAW_03 (Karol S2, Ligeia S2) 3 → 7, t13 → t14; RAW_04 (Flora,
  Ligeia S2) 3 → 7, t32 → t28; RAW_05 (the same) 0 → 0, t27 → t22; RAW_06 (Rufus S2, Bradley S2) 47 → 47, t29 → t26;
  RAW_07 (Fred S3, Bradley S2) 13 → 11, t42; RAW_08 (Rufus S2, Bradley S2) 42 → 44, t35 → t32. Roll-up: called 5/13 →
  5/13 (the same five), median turn in band 3/13 → 2/13 (RAW_02 leaves its 12-14 band); Ambusher redirect 5/13, 2/13 →
  1/13. [11d] trigger medians and [11e] kill shares move with the clocks (Ambusher sim / report median 7.1x → 6.7x,
  Volley 2.4x → 2.5x, Gunpowder 1.6x → 1.7x; held-cell median 4.33x unchanged). Nothing is fitted to any of them.
  `py -m pytest wos_sim` 960 passed, 8 skipped, 21 xfailed (943 / 8 / 21 before: +17, the new file).
- **Literal audit:** no new numeric constant -- the added code carries sign checks against 0, copy counts, the
  ladder's level-5 index the parser already uses, and a -1 index sentinel; every value comes from the catalog row or
  the skill text (Sonya S2's split from the catalog's own rows, checked against a ladder of the text).
- **ASSUMED / open:** which attack is "the next attack" (the attack-counter order Infantry → Lancer → Marksman, carried to
  the next turn after the side's last attacker); Sonya S2's +75 % credited to the normal attack rather than a Kills-row
  burst (no Sonya S2 report read); extra attacks on one class add (Reina + Wayne, Wayne copies; M08's 1.75 × flagged);
  Flora S1's cross-class coverage (not) and face-value size, as Mia's; Rufus S2 / Sonya S2 re-read by extending the
  brief's Cara S2 reading of the 2026-10-02 owner decision -- to confirm. Seen, not changed: Gwen S2 counts side attack
  events (the G06 README's owner reading is two triggers per class).

## 2026-10-10 (later) -- Mia S1 read by its text: a target curse that reaches bursts (More_Joiner_Tests M06 / M07); lab_engine only

**lab_engine only (`heroes.py`, `engine.py`); the army engine (its per-attack guardrail included), the catalog, the
router, the gate and its baseline are unchanged.** Measurement: `GAME_RULES.md` §6v "The second 1,027-turn batch"
(`wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/more_joiners_fit.py` [6]; Type 2, never fitted). Design:
`STAGE8R_DESIGN.md` v2.6 (§4.7, §4.7.1, §4.11, new test T9e).

- **Mia S1 "Bad Luck Streak" is a TARGET CURSE** (`heroes.TARGET_CURSES`, `is_target_curse`, `_add_curse`,
  `LabMods.add_curse / curse_factor`, `Channels.curse`, applied by `engine._channel_inc / _channel_packets / _redirects
  / _troop_inc` beside `Channels.factor` as an exact Fraction). Was (4fcce0d): the army engine's per-attack guardrail
  -- +30 % on the rolling class's NORMAL attack, in its damage-dealt pile, ×1.000 on every burst -- which the text
  ("cursing the target, increasing their damage taken") and M06 / M07 contradict. Now: each attacking class rolls
  p = 0.5 on its attack event (once per turn); a class that rolled curses the struck (front) class for the rest of
  the turn, and ITS hits on it that turn -- the normal attack, Wayne's extra attack, its bursts (the Kills-row
  credit) -- are × (1 + x), a damage-taken factor of its own (a product with the damage-dealt pile, the extra-damage
  pile and Gwen S1's factor); copies share one status (a class is cursed with chance 1 − (1 − p)^k, the curse applied
  once); levels by the text (L3 +30 %).
- **Labels:** the form MEASURED (M07 burst ×1.181 beside Wayne, who leaves the burst alone; M06 ×1.419 = Gwen's ×1.20 ×
  1.18 -- the product, one pile ×1.35 rejected); the own-class coverage, the roll stream (the per-attack-event stream
  MEASURED for Gregory S2 / Rufus S3, STAGE7A §4.2) and the copies (the Flora convention) ADOPTED; cross-class coverage
  (an earlier-attacking class's curse also covering a later class's hits that turn: ×1.225 with two attacking classes)
  OPEN, the engine's "not" ASSUMED, deciding test T9e (Mia alone on the 1,027-turn instrument with and without the
  three defender Infantry); the face-value size ASSUMED (×1.15 against the measured ×1.18, NOT fitted). Mia's per-row
  label is "target curse (per attack) ..." (ADOPTED; was "per-attack curse ... not the bursts", ASSUMED);
  `CHANCE_FACE_VALUE_OPEN` rewritten for the new reading; the LabMods note "two damage-taken increases together are
  unmeasured" now reads the product MEASURED for Gwen × Mia (M06). The extra attack still carries the class's roll of
  the turn without re-rolling it (ASSUMED; the rule now names the curse).
- **Rows re-encoded: Mia S1 only.** The catalog's per-attack FOE damage-taken increases are Mia S1 and Flora S1; only
  Mia's text names the target's damage taken (a catalog sweep pins it). Flora S1 ("a 50 % chance of increasing
  enemies' Damage Taken") keeps the army engine's reading. `loader.py`'s Mia S1 row (Foe / Target / Damage Taken +50 % /
  Both / p = 0.5) is unchanged: only the lab engine's reading of it moved.
- **Replays** (`test_lab_engine_mia_curse.py`: 40 CRN seeds, the shield-free one-direction run, the defender dealing):
  every Aisling S3 firing is M04's credit (× Gwen's 1.20 in M06) or that × 1.30, exactly; burst ratio to M04 -- M06 mean
  ×1.3806, 5-95 % [1.3505, 1.3975] (the engine's expectation 1.20 × 1.15 = ×1.380; observed ×1.419), M07 mean ×1.1514,
  [1.1383, 1.1652] (expectation ×1.150; observed ×1.181): both observations sit above the engine's 95th percentile for
  one battle -- the game runs ~3 points above the face value (OPEN). Clock: M06 ×1.380 [1.365, 1.394], M07 ×1.352
  [1.340, 1.363] (observed ×1.463 / ×1.476). Seed 0 (`test_lab_engine_more_joiners.py`): M06 burst ×1.200 → ×1.368,
  clock ×1.350 → ×1.375; M07 burst ×1.000 → ×1.165, clock ×1.338 → ×1.360; every other M row identical.
- **Tests:** new `test_lab_engine_mia_curse.py` (6: the forced curse lifts the normal hit and S3's credit by (1 + 0.30)
  exactly and Gwen's 1.20 multiplies on top, forced off Mia changes nothing; own-class / struck-class only, the OPEN
  cross-class rule pinned; two copies forced = one, the four per-copy outcomes give 1 − 0.5² = 3/4 exactly, the real CRN
  rolls 0.749 / 0.492 of 4,000 turns with two / one copies; the M06 / M07 replays above; the catalog sweep).
  `test_lab_engine_more_joiners.py`: the test that pinned the guardrail reading (×1.000 on the burst) is replaced by
  the target-curse check on the seed-0 runs; the M01-M11 assertions are unchanged.
- **Gates (against a clean archive of 0e4a408):** `py -m wos_sim.backtest` PASS, ratchet 39/39 (SOURCE 4/4, EVIDENCE
  35/35, 0 IMPROVED, 0 DROPPED), output byte-identical; `py -m wos_sim.regression` ALL GREEN, byte-identical;
  `py -m wos_sim.formula_research.stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs);
  `stage8r_scoreboard.py --rows`: [1]-[10], [11a] and [11b] byte-identical (no corpus row carries Mia); [11] moves only
  on the two real battles with a Mia (a captain at the assumed level 5 in both; the Flora battles T12_03 / T12_04 /
  RAW_04 / RAW_05 are identical). [11c] T12_05 (the owner's Mia rally, the attacker; real winner the defender, clock
  20-45): R4 default 0/50, turns 17 [15, 20] → 15 [13, 18]; Ambusher redirect 0/25, 17 [15, 20] → 15 [13, 19]; R3 0/25,
  19 [18, 22] → 17 [16, 19]. RAW_02 (Mia captaining the defender; real winner the attacker): R4 default 48/50 → 47/50,
  turns 12 [10, 14] unchanged; Ambusher redirect 25/25 → 24/25, turns 12 [10, 13] → 12 [10, 14]. The roll-up is
  unchanged (R4 default called 5/13, median turn in band 3/13). [11e] RAW_02 kill shares: att Ambusher 7.6 % / 19,115
  per trigger → 7.7 % / 18,879; att Volley 49,773 → 46,828 per trigger; def Ambusher 6.1 % / 10,255 → 5.8 % / 10,263;
  def Volley 5.7 % / 23,121 → 4.7 % / 18,622; the Volley median 2.4x, range 2.3x - 3.0x → 2.1x - 2.4x; the held-cell
  counterfactual T12_05 def 4.36x → 4.24x, RAW_02 att 4.24x → 4.36x, def 4.44x → 4.43x; the Ambusher held-cell median
  1.9x (0.7x - 4.3x) → 1.8x (0.8x - 4.3x). `py -m pytest wos_sim` 943 passed, 8 skipped, 21 xfailed (937 / 8 / 21
  before: +6, the new file; the More_Joiner_Tests folder present).
- **Literal audit:** no new numeric constant -- the added engine code carries only 0 / 1 identities and copy counts;
  the measured ratios live in evidence strings; the 40 CRN seeds are the test's sample size.
- **Open:** cross-class coverage (T9e); Mia's ×1.18 against the face ×1.15 (other candidates: a re-roll on Wayne's extra
  attack -- M07's clock --, curse persistence); copies at different levels (the per-attack union keeps the first copy
  that fired that turn, the army engine's merge, not the highest level -- untouched, no battle has one); a class with
  two attack events in a turn (Volley's second event) rolls once and carries the roll on both (ASSUMED, no battle).

## 2026-10-10 -- Wayne's extra attack carries the kill-dash pile; Wayne copies and Mia S1 labelled (More_Joiner_Tests M01-M11); lab_engine only

**lab_engine only (`heroes.py`, `engine.py`); the army engine, the catalog, the router, the gate and its baseline are
unchanged.** Reports: `wos_sim/data/experiments/More_Joiner_Tests_2026-10-09/` (M01-M11: the 1,027-turn Mr Garvey
instrument of the Gwen_Joiners G-series; Type 2 by the defender's Crystal Shield and Mia's chance, never in the corpus,
never fitted; analysis `more_joiners_fit.py`). Design: `STAGE8R_DESIGN.md` v2.5 (§4.7.1).

- **Wayne S1's extra attack carries the extra-damage pile's KILL-DASH members** (`heroes.Channels.event_weight`,
  `engine._Direction._troop_inc`): X × the normal event × (1 + P), P = the members active that turn (Aisling S2 on its
  turns, a Sonya row), so a class's turn is (1 + P)(1 + X) normal events -- it was (1 + P) + X. Still no Kills-row
  burst of its own (S3's credit does not move). MEASURED on two battles: M09 (Wayne L4 alone) 0.216 of a normal
  Marksman event per turn against 0.200 for a plain normal attack and 0.220 carrying S2's +30 % on every third Wayne
  turn; G07 (Wayne L3) 0.161 against 0.150 / 0.165; bursts ×0.995 / ×0.988. Level 4 joins level 3 as MEASURED
  (`EXTRA_ATTACK_SKILLS["measured_levels"] = (3, 4)`, data). The rule "an extra attack does not carry the extra-damage
  pile" (ADOPTED) is replaced by "... carries the kill-dash members ..." (MEASURED). M10 (Wayne + Rufus L5, clock
  ×1.5103, burst ×1.2415): the extra attack carries the Attack buff -- already so.
- **Wayne copies: additive, ASSUMED** (was ADOPTED; `EXTRA_ATTACK_SKILLS[...]["copies"]`): M08 (two L4 copies)
  measured 1.75 × one copy (additive 2.00, one shared status 1.00), NOT fitted; mechanism open, deciding test three
  copies. The generic "copies share ONE status" rule no longer fires for an extra attack (it contradicted the
  arithmetic).
- **Mia S1, labels only (the chance arithmetic is unchanged):** the engine keeps the army engine's per-attack guardrail
  -- rolled per attacking class each turn (p = 0.5), the curse credited to the rolling class's NORMAL attack against
  the struck class, in the damage-dealt pile (×(1.04 + 0.30) / 1.04 when rolled, EV ×1.144 beside Aisling S1),
  ×1.000 on every burst. Measured: ×1.18 on the burst (M07 ×1.181 beside Wayne, who leaves the burst alone; M06 ×1.419
  = Gwen's ×1.20 × 1.18, the product, one pile ×1.35 rejected) and ~×1.19 on the clock, against the face EV ×1.15.
  New `heroes.CHANCE_FACE_VALUE_OPEN` ("Mia measured x1.18 at L3 against the face EV x1.15 (M06, M07, 2026-10-09);
  extra proc opportunities (the defender's Infantry also attack) or curse persistence are candidate mechanisms,
  open") behind an ASSUMED rule; the per-row label of a per-attack FOE damage-taken curse (Mia S1, Flora S1) now says
  what the engine does (it said "its own factor ... bursts included"): ADOPTED, ASSUMED for Mia. The extra attack does
  not re-roll the curse (it rides on the turn's roll through the channel factor): ASSUMED -- M07's clock ×1.4756 is
  2-3 % above Wayne × Mia independent (1.4255-1.4383).
- **Replays (engine shield-free, the defender's side dealing; every report abstains `gatot_shield_mechanism_unknown`),
  ratios to M04, clock engine / observed, burst engine / observed:** M01 Sonya L4 1.143 / 1.149, 1.123 / 1.153; M02
  Hendrik L4 1.199 / 1.215, 1.200 / 1.199; M03 Dominic L5 (14 troops) 1.240 / 1.236, 1.237 / 1.181; M05 (no attacker
  Gatot) 2.042 / 2.717, 2.0425 / 2.490; M06 Gwen + Mia 1.350 / 1.463, 1.200 / 1.419; M07 Wayne + Mia 1.338 / 1.476,
  1.000 / 1.181; M08 2 × Wayne 1.353 / 1.337, 1.000 / 1.005; M09 Wayne 1.176 / 1.193, 1.000 / 0.995; M10 Wayne + Rufus
  1.470 / 1.510, 1.250 / 1.241; M11 2 × Rufus 1.500 / 1.542, 1.500 / 1.496 (M04: 729 engine turns, 2.264 troops per S3
  firing; 1,027 observed). M01 under the damage-dealt-pile reading gives ×1.154 (the observed ×1.153; G06 read the
  extra-damage pile: the two Sonya battles disagree by ~3 %, Sonya stays SUPPORTED). M03: both channels, 13 troops
  ×1.192; normal-only ×1.038 (14) / ×1.000 (13); the 14th troop's C factor √(14/13) = ×1.038. M05: the engine reads
  the panel only (the frozen Gatot kit absorbs Golden Guard and Royal Legion in the cells): burst ×2.0425 against
  ×2.490 (×2.516 with the two rows dropped), and with no shield its clock sits at its burst (×2.042) against the
  observed ×2.717. Wayne battles of the G-series: G07 / G08 clock ×1.121 → ×1.133 / ×1.388 → ×1.404 (observed ×1.144
  / ×1.451); bursts unchanged.
- **Tests:** new `test_lab_engine_more_joiners.py` (10: the Wayne L4 packet exactly under Fractions on the channel and
  troop-layer paths, beside S2 and beside a Sonya row; two copies add exactly, ASSUMED provenance pinned; M01-M11 built
  from the folder with `build_corpus.parse_v2_file` (skipped without it): burst ratios ASSERTED for M02 1.20, M11 1.50,
  M10 1.25, M09 / M08 1.00 (the engine's reading exactly, the observed within 1 %), Mia's engine encoding pinned
  (×1.000 / ×1.20 on the M07 / M06 bursts, ASSUMED provenance); everything else printed).
  `test_lab_engine_extra_damage.py`: the Wayne L3 test follows the new packet (×(1 + e2) on turns 12 / 24; the
  "carries" rule MEASURED). No other test changed.
- **Gates (against a clean archive of 62de0b3):** `py -m wos_sim.backtest` PASS, ratchet 39/39 (SOURCE 4/4, EVIDENCE
  35/35, 0 IMPROVED, 0 DROPPED), output byte-identical; `py -m wos_sim.regression` ALL GREEN, byte-identical;
  `py -m wos_sim.formula_research.stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs);
  `stage8r_scoreboard.py --rows` byte-identical, [1]-[11] (no corpus row and none of the 13 real battles carries
  Wayne; the Mia / Flora label change moves no number or roll-up); `py -m pytest wos_sim` 937 passed, 8 skipped, 21
  xfailed (927 / 8 / 21 before: +10 new tests, with the More_Joiner_Tests folder present).
- **Literal audit:** no new numeric constant; the one new non-structural literal is the level M09 fought
  (`measured_levels` 3 → (3, 4), data); the measured ratios live in evidence strings only.
- **Open:** Wayne copies (three copies), Mia's x1.18 (a re-roll on the extra attack, the defender Infantry's own rolls,
  curse persistence) and whether the curse reaches bursts at all in the engine's reading, Sonya alone vs G06 (M01
  reads the damage-dealt pile), M03's fourth troop, the clock's structural excess (T9d; M05's observed clock / burst
  ×1.091 without the attacker's Gatot fits the flat shield and the exponent reading alike, `more_joiners_fit.py` [7]).

## 2026-10-09 -- The extra-damage pile, Sonya S1, Wayne's extra attack, Dominic / Hervor damage-dealt rows (the 1,033-turn instrument G01-G08); lab_engine only

**lab_engine only (`heroes.py`, `engine.py`); the army engine, the catalog, the router, the gate and its baseline are
unchanged.** Measurement: `GAME_RULES.md` §6v "The 1033-turn instrument"; design: `STAGE8R_DESIGN.md` v2.4 (§4.7.1).
Reports: `wos_sim/data/experiments/Gwen_Joiners_2026-10-09/` (G01-G08; the files declare Type 2 for the defender's
Crystal Shield and stay out of the Type-1 corpus; the defender takes no damage, so clock and burst are deterministic).

- **The EXTRA-DAMAGE pile** (`heroes.EXTRA_DAMAGE_ROWS`, `LabMods.extra_inc`): rows worded "X % extra damage every N
  turns / attacks" or "increasing Damage by X %" (not "damage dealt"). Per (side, class, turn) the members credited
  to the normal attack -- Aisling S2 on its turns (a kill dash), Sonya S1 -- ADD into P; the class's normal attack is
  × (1 + P), its own factor multiplying the damage-dealt pile; a Kills-row member (Aisling S3) is credited
  e × (1 + P). The turn's total is the normal attack plus the credits, so the credits sum to the damage.
  - Aisling S2 lifting S3 ×1.30: MEASURED on two instruments (L01: 24 % × 1.30 = 31.2 % of the normal-turn kills;
    G01: 44 % against 32 % × 1.30). It reverses v2.3's "S2 does not lift the burst" (ASSUMED) and takes S2 out of the
    damage-dealt pile.
  - The pile as its own factor: MEASURED on the burst (Jasser x1.239 / x1.240 = (1.04 + 0.25) / 1.04 on the S2-lifted
    burst; ×1.187 if S2 sat in the damage-dealt pile), ADOPTED on the normal attack.
  - Sonya S1 → the pile: SUPPORTED (G06: burst ×1.370 = Hendrik's ×1.20 × 1.14, against (1.34 + 0.20) / 1.34 =
    ×1.149); G05 (four defender Infantry) FLAGGED, never fitted. No other "increasing Damage by" text exists.
  - Members by wording, ADOPTED (each its own Kills-row burst, lifted only by a pile row on its class, in practice a
    Sonya joiner): Gordon S1, Gwen S2 / S3, Ligeia S2, Ursar S3, Blanchette S2, Vulcanus S2 (frozen kit). Not members:
    Blanchette S3, Cara S3, Wayne S2 (target-class bonuses), Ligeia S3, Magnus S3, Cara S2, Reina S1. A catalog sweep
    fails on a new text of either member form.
- **Wayne S1 = an extra attack** (`heroes.EXTRA_ATTACK_SKILLS`): every 4 turns (first at 4) each firing class adds
  X % of its normal event without the extra-damage pile (law rate × damage-dealt pile × damage-taken factors),
  credited to the normal attack, never a packet; the catalog's flattened row (+100 %, Skills) is no longer a packet in
  lab_engine. Level-3 size MEASURED (G07 clock ×1.144, bursts ×0.988; G08 ×1.451 with Jasser); other levels by the
  text (ADOPTED); "not the pile" ADOPTED; not an attack for the counters (MEASURED for King's Bestowal: both Gatot S2
  counters 903 / 712; ADOPTED for the channels' counters); no shield or troop-proc interaction and pooling like the
  attack ASSUMED. Copies each fire (ADOPTED).
- **Damage-dealt rows on both channels** (`heroes.RETAGGED_BOTH`): Dominic S1 / S3 and Hervor S3 say "increasing
  (their) damage dealt by" (Jasser / Jessie's wording) but the catalog tags them Normal: read on both channels, ADOPTED
  by wording. Hervor S3 was found by the new catalog sweep (the joiner red team's same OPEN item); untested on a Kills
  row (design test T9c).
- **Gwen S1**: its damage-taken factor is its own factor beside the damage-dealt pile -- MEASURED (G03 2026-10-09: Gwen
  + Jasser = the product on clock 1.5395 and burst 1.498; one pile off by 3.6 %); its OPEN / scope labels are cleared
  (`heroes.DT_INCREASE_MEASURED`). No arithmetic change.
- **Replays (shield-free diagnostic; every report abstains `gatot_shield_mechanism_unknown`):**
  - G01-G08 2026-10-09, S3 burst per full firing against G01 (engine / observed): G02 1.200 / 1.198, G03 1.4885 /
    1.498, G04 1.2404 / 1.239, G06 1.3846 / 1.370 (the brief's (1.34 + 0.20) / 1.34 × 1.20 = 1.379: 0.4 %), G07 1.000
    / 0.988, G08 1.2404 / 1.240; G05 (flagged) 1.485 / 1.487 -- the C pooling rule gives the 14th defender troop
    √(14/13) = ×1.038 on the Marksmen (reported, not used). Clock against G01 (the defender's side dealing, engine
    shield-free wipe / observed): G02 1.200 / 1.215, G03 1.487 / 1.540, G04 1.240 / 1.271, G05 1.521 / 1.568, G06
    1.415 / 1.441, G07 1.121 / 1.144, G08 1.388 / 1.451 -- the engine applies every multiplier at face value; the ~1.5 %
    over-delivery per ×1.2 is STRUCTURAL and OPEN (design test T9d). G01's shield-free wipe: 733 turns (754 before).
  - L01-L12: every S3 burst ×1.30 (L01 19.82 → 25.77 troops per full firing; the ratios between rows unchanged); L01's
    credit per firing / the Marksmen's normal turn = 0.3120 = 0.24 × 1.30 (/ the whole side's normal turn 0.3075:
    the engine's four T7 Infantry carry 1.4 % of the normal damage, the report's three joiner Infantry made 3 of 700
    kills). L12's clock 15 → 14 (observed 15; S2 now multiplies the damage-dealt pile instead of adding to S1's +4 %);
    every other clock unchanged.
  - Gwen 2026-10-08 G01-G05: burst ratios unchanged (×1.100 / ×1.155 / ×1.000 / ×1.2058); G03's clock 16 → 15
    (observed 17).
- **Tests:** new `test_lab_engine_extra_damage.py` (14 tests: the synthetic credit e3 × (1 + e2) exactly, Sonya /
  Jasser / Gwen / Reina / Wayne / Dominic, the troop-layer path, the catalog sweeps, G01-G08 2026-10-09 built from the
  folder with `build_corpus.parse_v2_file` (skipped without the folder), L01, the 2026-10-08 G01-G05 ratios).
  `test_lab_engine_lethality_ladder.py`: the S2 test is rewritten for the reversed reading
  (`test_aisling_s2_is_in_the_extra_damage_pile_on_its_turns_and_lifts_s3`: pile, lift, MEASURED provenance); its
  docstring and one comment follow. No other test changed.
- **Gates (against a clean archive of 80ff255):** `py -m wos_sim.backtest` PASS, ratchet 39/39, output byte-identical
  (no row moves); `py -m wos_sim.regression` ALL GREEN, identical; `py -m wos_sim.formula_research.stage6_validate`
  byte-identical (exit 1, the standing D6 / W6 FAILs); `py -m pytest wos_sim` 927 passed, 8 skipped, 21 xfailed (913 /
  8 / 21 before: +14 new tests); `stage8r_scoreboard.py --rows` [1]-[10] identical (no corpus row carries Aisling,
  Sonya, Dominic, Wayne or Hervor S3; Gordon / Ursar bursts have no pile row beside them), [11c] report-only shifts on
  the two Dominic-captained battles only: T12_01 median turns 19 → 18 (R4), 20 → 19 (redirect), 20 → 19 (R3); T12_02
  60 → 58, 67 → 63, 38 → 37; the real-winner shares unchanged; the held-cell Ambusher lines of both move slightly.
- **Literal audit:** no new numeric constant; the only non-structural literal is the level the G07 / G08 battles
  fought (`EXTRA_ATTACK_SKILLS["measured_levels"] = (3,)`, data).
- **Open:** Sonya alone and Hendrik alone (T9a / T9b), Dominic on a Kills row (T9c), the clock's structural excess
  (T9d, a Gatot-free rung), the total on a burst turn -- (1 + P)(1 + e) here against `joiners_0909_fit.py`'s additive
  1 + P + e (2.6 % on the baseline burst turn; the L01 "24 % × 1.30 exactly" decomposition is this reading's), the
  target's Defense on a burst (T4d), the Gatot shield (T3).

## 2026-10-08 -- Gwen / Reina / Jessie-Jasser rungs (G01-G05): labels only in lab_engine, five Type-1 reports

Reports: `wos_sim/data/experiments/Gwen_TargetDT_2026-10-08/` (G01 baseline = L11 replicated; G02 Gwen L2; G03 Gwen L2 +
Hervor L1; G04 two Reina copies L1 + L2; G05 Jessie L1 + Jasser L1 + Gwen L2), corpus rows 298-302. Measured (GAME_RULES
6v): Gwen's "target damage taken" is permanent, covers the whole struck stack and multiplies bursts; Reina's normal-attack
damage does not reach bursts; copies of Reina, Jessie / Jasser add in one pile; a joiner's skill covers the whole side
whatever troop the joiner brings. Engine replay matched every ratio (burst x1.100 / x1.155 / x1.000 / x1.206; clocks the
law's), so `lab_engine/heroes.py` changes only provenance labels: `NORMAL_ONLY_MEASURED` (Reina S1: the "does not lift a
burst" rule is MEASURED), the damage-taken-increase rule text (MEASURED permanent / whole-stack / bursts; own factor
ADOPTED). No arithmetic moved; gates unchanged.

## 2026-10-08 (latest) — Own-event bursts measured (ladder L01-L12); Aisling S2 is not a packet; R07 corpus correction; lab engine only

**Lab engine, one catalog channel and the corpus; no router, app, gate or baseline change, and the army engine's
numbers are identical.** The measurement is `GAME_RULES.md` §6v; the design is `STAGE8R_DESIGN.md` v2.3.

- **What the ladder measured (Type 1, 12 reports, `Lethality_Attack_Joiners_2026-10-07/`):** Attack, Lethality and
  damage dealt are one product with exponent 1 each, for the normal hit and for an own-event burst (Aisling S3's Kills
  row: 8.0 × m per full firing; the +5 % / +10 % twins byte-identical). The two-channel reading (Lethality as a
  separate true-damage channel for skills) is rejected. Open: the target's Defense on a burst (new test T4d),
  flat-amount packets (T4), the Gatot shield (T3).
- **Corpus:** R07's third Seo-yoon (nanomart) is Skill 1 level 3 (+15 %; owner, 2026-10-08), so R07 is +25 % Attack.
  Carried by `_corpus/corrections.json` with a new minimal key, `<side>_hero_levels` (`build_corpus.py`: hero and
  slot matched exactly; a miss is reported). The source JSON stays as OCR'd. Rebuilt: every other row is unchanged.
- **Catalog:** Aisling S2's own-side row moves from the Skills to the Normal damage channel (`wos_sim/loader.py`): the
  report shows a kill dash for S2 in all twelve battles. The army engine still makes it a packet through its duration
  rule, as it already did for Ligeia S3 (coded Normal), so its numbers are unchanged (Gen-16 encoding pin updated).
- **lab_engine (`heroes.py`):**
  - `is_packet_row`: a +damage row on the NORMAL channel is an increase on the class's normal attack on its turns,
    credited to that attack, never a packet (ASSUMED reading of the kill dash). It moves exactly two catalog rows:
    Aisling S2 and Ligeia S3. Ligeia S3 is ASSUMED on weak evidence: reports 003-005 show no Kills value for its S3
    row, but the rows were read by position and the icons are unidentified. Identifying it is on the owner's check
    list (`STAGE8R_DESIGN.md` §6). A catalog sweep test fails on any new row on this path until it is listed with its
    evidence.
  - `LabMods`: damage-dealt INCREASES on one (side, class, channel) ADD in one pile, (1 + Σ) / (1 + Σ cuts), where the
    army engine multiplies them. MEASURED for copies of one skill from different owners (R09 / R10 = R03 / R04;
    ceil(T0 / 1.10) = 21 = R09, while ×1.1025 gives 20). ADOPTED across heroes (Aisling S1 beside the Jassers) and for
    the T12 rows (`troops.t12_sums` too), by analogy with the Health ladder (§6t). With Aisling S1 in the pile, every
    clock of the ladder still fits (T0 narrows to (22.0, 22.0096]). Cuts stay one divisor, a negation still zeroes,
    damage-TAKEN increases keep the product. The army engine is unchanged.
  - `MEASURED_BURSTS`: Aisling S3's burst is X % of its event's law damage, dealer side MEASURED; the target side
    ADOPTED until T4d. No factor was added: the packet code already used the hit's own terms.
  - ASSUMED, stated in provenance: S2's increase does not lift the S3 burst fired on the same turn.
- **Replay L01-L12 (all twelve abstain, `gatot_shield_mechanism_unknown`; shield-free diagnostic):**
  - R07 goes from 18 to 17 turns and from 22.80 to 24.78 troops per firing (×1.25) after the correction.
  - The added damage-dealt pile moves three things:
    - the Jasser rungs' bursts: L08 20.82 → 20.78, L09 21.86 → 21.73, L10 22.95 → 22.68;
    - L12's clock, 14 → 15 turns (observed 15): Aisling S2's +30 % now adds to S1's +4 % instead of multiplying;
    - nothing else: every other clock and S3 burst is unchanged.
  - Aisling S2's packet (173 troops of damage in L01) is now part of the normal attack.
  - The engine's burst is 6.94 kills per firing against 8.0 observed.
- **Tests:** new `test_lab_engine_lethality_ladder.py` (16 tests). Its replay builds the twelve rows from the
  experiment folder's JSON files with the corpus builder's parser and `corrections.json`, so it does not depend on a
  rebuilt `TYPE1_CORPUS.json`. A separate test checks the built rows equal the corpus rows, and skips when the corpus
  has not been rebuilt with the ladder. The R2 / R3 row-count guards no longer depend on the total: R2 checks that
  the channels reproduce all but one of the frozen kit's rows, and R3 leaves rows of folders registered after R3 out
  of its count. Both pass on 279 and on 297 rows. The Gen-16 encoding pin in `test_pvp_turn_engine.py` now expects
  Normal for Aisling S2's own-side row.
- **Gates** (against a clean archive of 9942a1f, and 9942a1f plus the owner's 2026-10-07 corpus registration):
  - `py -m wos_sim.backtest`: PASS, ratchet 39/39. The twelve L rows answer 0 reproduced, 2 NOT REPRODUCED (L01, L11:
    no joiners; the army engine calls the right winner in 6 / 5 turns against 23 / 19) and 10 NOT EXPRESSIBLE
    (a joiner's skill level cannot be carried). This output is identical to the registration-only base.
  - `py -m wos_sim.regression`: ALL GREEN.
  - `py -m pytest wos_sim`: 914 passed, 7 skipped, 21 xfailed (base 898 / 7 / 21; the 16 new tests).
  - `stage6_validate`: exit 1 with the standing D6 / W6 FAILs. Its output is byte-identical to the registration-only
    base; against the clean base, only the row accounting moves (279 → 297, +18 multi-class rows excluded).
  - Scoreboard `--rows` against the registration-only base, sections [1]-[8]: one L07 line changes (joiner
    L1 → L3).
  - Scoreboard [9] (R2 report readings; no gate, no ratchet):
    - Under the all-channels reading, the lab-kit rows AV01-AV03 go from ABSTAIN to REPRODUCED (t265 / 277 / 288
      against 264 / 277 / 287): Ahmose S2 and S3 now add.
    - "Gatot's rows through the channels" now reads 71 → 70 reproduced (was 68 → 70).
    - A02's engine count of Ahmose S3 firings moves from 185 to 188 (the row still abstains).
    - The printed Vulcanus frozen-kit text changes.
  - Scoreboard [11] (real battles, report only, never tuned) moves for two reasons:
    - Ligeia S3 is now an increase on the normal attack. This affects the five Ligeia-captained battles (T12_03,
      T12_04, RAW_03, RAW_04, RAW_05).
    - Damage-dealt increases now add, which moves every battle a little.
    - Net: R4 calls 5 / 13 and R3 4 / 13 (5 / 13 before this change). The median end turn falls in the clock band
      3 / 13 under R4 (was 1) and 2 / 13 under R3 (was 1). The Ambusher's kills per trigger run 7.1× the reports
      (was 7.3×).

## 2026-10-07 — Troop skills and the T12 skills in the lab engine (Stage 8R step R4); not wired

**Lab engine only: no router, app, army-engine, corpus, gate or baseline change.** The router's reading keeps
`troop_skills=False`, so no app answer changes; every R1 router input is identical with the layer on or off.
`STAGE8R_R4_REPORT.md` has the details and the troop-skill table.

- **Passives, each once (ratchet rule 2 in code):** every frozen cell records the passives its own source rows had
  ACTIVE (`troops.cell_passives`), and the engine adds only what the cells used do not already carry.
  - The T1 counters ride in their MEASURED K cells (Inf→Lan, Lan→MM, MM→Inf), so the engine never adds one: no
    battle gets ×1.21 (tested over every class pair, T1–T10, FC 0–10).
  - Bands of Steel is Infantry Defense +10 % when the ATTACKER is a Lancer (not a Lancer buff).
  - Body of Light is Infantry only.
  - Flame Charge is read as Marksman Attack (ADOPTED).
- **Troop procs, Type 2, CRN-seeded, one roll per CLASS attack event** (the stacks of a class share it; split
  invariance holds with procs on):
  - Ambusher 0.20 per own Lancer attack: an EXTRA whole-stack attack on the enemy Marksmen (owner rule); the redirect
    reading is a branch.
  - Volley: a second attack event.
  - Crystal Lance ×2 / Gunpowder ×1.5 (+ Flame Charge's extra).
  - Crystal Shield: 36 DAMAGE off the event, converted by the law's own clock to 36 / (K D H G_w G_l) troops
    (ASSUMED; about 10⁻⁷–10⁻⁶ troops per hit in the real battles).
  - Incandescent Field: half the hit (the 1/1.5 divisor reading is a branch).
  - Received-hit procs roll for the class an event strikes.
- **T12 pooled:** Meridian Phalanx's Infantry damage-taken cut goes into the one divisor with the lab-kit and Body of
  Light cuts (MEASURED form). Damage-dealt rows (Meridian Phalanx, Starfire increases; Indomitable Wall's cut on the
  enemy) pool with the hero channels' sums (ADOPTED). Levels from the profile's `t12_stack`, clamp 24.
- **Army scale:** R3's per-troop landing is jumped in whole cycles, exactly (same Fractions, same focus; equivalence
  test). Tiers above T10 are refused unless the report-only stand-in is asked for.
- **Scoreboard [11]: the 13 real battles** (report only; n = 50 runs, CRN):
  - The real winner is called (more than half the runs) in 5 / 13 under R4, the Ambusher redirect branch and the
    troop-free R3 engine alike. R4 gains RAW_01 and loses T12_04.
  - The median end turn lands in the observed clock band in 1 / 13.
  - Ambusher triggers run at the reports' rate (sim 0.17–0.21 per turn, reports 0.07–0.26). The owner rule's
    whole-stack strike, though, kills about 6× the reports' Kills per trigger (median over 13 sides; Volley 2.5×,
    Gunpowder 1.8×). Reported, never tuned (design A12).
  - RAW_07's report shows 12,584 Ambusher kills (7 procs) against a side with no Marksmen. The pre-condition reading
    (no target, 0 kills) is IMPOSSIBLE on that row; the default is now the rearmost standing class (ASSUMED; 3,211 per
    trigger against the report's 1,798; the `front` branch gives 1,807). One Type-2 sample: reported, not used to choose.
- **No lab row moves:** the 29 rows with a T7+ class or FC ≥ 3 are R4 = troop-free on all 76 comparisons. The one row
  where a passive would apply (v9c_7500, T6 Lancers → T7 Infantry) is RELATIVE ONLY.

Gates: `py -m wos_sim.backtest` PASS 39/39 (0 IMPROVED, 0 DROPPED; output byte-identical to R3). `py -m wos_sim.regression` ALL GREEN. `py -m pytest wos_sim` 898 passed, 7 skipped, 21 xfailed. `stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs). Scoreboard: [1]–[10] byte-identical; [11] is new.

## 2026-10-07 — The lab engine handles sides with more than one class (Stage 8R step R3); not wired

**Lab engine only: no router, app, army-engine, corpus, gate or baseline change.** The router still declines every
multi-class input: no multi-class shape is reproduced by its own reading on the corpus, so its domain widens by
nothing. `STAGE8R_R3_REPORT.md` has the details.

- **Targeting (MEASURED order):** every dealer stack hits the enemy's front class (Infantry, then Lancers, then
  Marksmen). The backline takes nothing until the front class is dead. Rates of several dealer stacks onto one
  target add.
- **Overflow (ASSUMED, HP-limited):** the damage beyond the front class's last troop goes to the next class in the
  same turn. There is no cadence rule and no tanking factor, except in the measured regime below.
- **Pooling per class (split invariance, eval-R3):** the stacks of one class of a side pool together, P =
  √(n_class × min of the two sides' starting totals), shared by count. The same troops filed in different stacks
  now give the same battle; per-stack pooling had let a 2 + 3 split beat its own 5 v 5 mirror. The side scope (the
  R0 branch) is printed beside it; class against side scope is ASSUMED until the pooling-scope ladder. L stays the
  diagnostic.
- **The duo regime (MEASURED, restricted to what was measured):** the stage-5 tanking factors (33/54/57 of 78) and
  the mop-up cadence (4/3 turns per unit, latency MM 2 / Lan 3) apply only to the Alpaca duo (a known copy) against
  Mueller's aura'd Gatot-led T1 front, on a measured rung: N = 2–5 Infantry, or 1 Infantry + k = 1–5 or 10
  backliners. No app profile carries a Gatot copy, so no app input is in it. In law mode it always abstains: the
  duo's clock needs the FITTED S-curve. The `front_hp` reading is HP-limited everywhere, for the owner's T6b.
- **Multi-unit Gatot-led fronts** get the one-unit front's guard: a dealer's shield-free clock is a lower bound, and
  the battle abstains where that clock decides. MuellerAlpaca_2v2 now abstains instead of answering 19 against 90.
  Its Gatot is aura'd; the earlier report's "inert" was wrong.
- **Mixed tiers of one class (ASSUMED, a choice):** the class is hit one troop at a time, the next from the stack
  with the most standing troops. This levels the stacks: with 9 T1 + 1 T3, the T3 dies last. A mixed-tier lab row
  whose surviving tier changes the reverse clock would decide it. Two identical stacks give exactly one merged stack.
- **Smaller changes:**
  - A Gatot-led dealer side of several stacks races the plain law as a lower bound, under the guard. Lancer stacks
    still abstain.
  - A hero packet that names another live class (Cara S3) lands on that class and is flagged R4.
- **Scoreboard [10]:** 25 multi-class rows.
  - **Class scope**, REPRODUCED / NOT / ABSTAIN: validator 2 / 5 / 18, gate 2 / 1 / 11 (+ 11 not expressible).
  - **Side scope:** validator 2 / 3 / 20, gate 1 / 2 / 11.
  - **The 2 reproduced rows** (EVIDENCE) do not exercise R3's targeting; one of them separates the scopes (class t4,
    side t5, against an observed 3).
  - The ColonelMuller_2v2 baseline rows stay on the army engine.
  - The army-scale rows are unchanged (one class per side).
  - **Anchor mode:** the cadence reading reproduces the duo ladders (its own source rows). The HP-limited reading gets
    the interval (55.2 against 54 / 57) but misses the first death (56 against 33).
- **Sections [1]–[9b] are pinned to the R2 reading** (`composition="stage5"`, `pool_scope="stack"`). They are
  byte-identical only because of that pin.

Gates: `py -m wos_sim.backtest` PASS 39/39 (SOURCE 4/4, EVIDENCE 35/35, 0 IMPROVED, 0 DROPPED; output byte-identical to R2). `py -m wos_sim.regression` ALL GREEN. `py -m pytest wos_sim` 868 passed, 7 skipped, 21 xfailed. `stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs). Scoreboard: sections [1]–[9b] byte-identical because they are pinned to the R2 reading (unpinned, 52 lines change: validator NOT REPRODUCED 84 → 86, ABSTAIN 82 → 80); [10] is new.

## 2026-10-02 — Every hero through the measured channels in the lab engine (Stage 8R step R2); not wired

**Lab engine only: no router, app, army-engine, corpus, gate or baseline change.** `lab_engine/heroes.py` lets the
turn-by-turn lab engine run any hero (3 captains, up to 4 joiners) at its recorded skill levels. It is reached only
when an adapter is asked for it (`battle_from_corpus(row, channels=True)` / `battle_from_matchup(m, channels=True)`),
so the router's answers and every existing path are byte-identical.

- **Skill definitions are the army engine's,** called rather than copied: catalog rows, SkillDef, triggers and chance
  rolls, status sharing and window refresh, and the channel arithmetic (piles, one divisor for cuts, products for
  increases, ×0 for a −100 % row). Three helpers are re-encoded with a change:
  - the packet row selection;
  - the next-attack curse;
  - the shared-status merge, which keeps the highest level.
- **Levels:**
  - a row's level-L value is the ladder in the hero's own skill text;
  - an unrecorded level is level 5, flagged ASSUMED.
- **Measured overrides:**
  - Ahmose S1 first fires on turn 4;
  - the measured proc streams of Lloyd S3, Gisela S2/S3, Gregory S2 and Rufus S3.
- **Damage skills:**
  - a packet is skill % × that stack's law damage, with no K_skill (ASSUMED until T4);
  - a packet aimed at a non-front class, or fired in the mop-up phase, is flagged, not applied.
- **Shields:** no absorb anywhere. The catalog's proxy rows (Gatot S2, Elif S3: +30 % Defense), and the damage bonuses
  coded as Attack (Lloyd S2, Sonya S2, Rufus S2, Cara S2), are applied as coded and labelled MISENCODED.
- **Statuses:**
  - "copies share one status" is MEASURED for Ahmose S1 and Flora S1 only, ADOPTED for every other skill;
  - "the highest level that fired" is ADOPTED (an L1 captain with an L2 joiner would decide it).
- **Frozen kits:**
  - The Eleonora / Patrick / Ahmose lab kits give identical answers through the channels on 30/30 rows, and
    Seo-yoon's fold on 112/112.
  - Gatot and Vulcanus keep their frozen kits.
    - Gatot: the cells were solved on Gatot-led instruments.
    - Vulcanus: the corpus records no Vulcanus level, so the channels take level 5 against the folds' level 1. At
      level 1 the channels reproduce 19 of 20.
  - Four catalog rows disagree with the measured Vulcanus mechanics: the S2 cadence (5 vs 6), the S2 counter
    (per stack vs per unit), an extra S2 damage-taken row, and the S3 window (3 turns vs 1 in 3). These are listed
    as inputs for R4 / R5.
- **Scoreboard [9]:** the 27 rows R0/R1 left with an unmodelled hero or joiner.
  - Validator path: 9 reproduce (3 source, 2 construction, 4 evidence, of which Elif and Ursar are
    non-discriminating).
  - **Out-of-sample evidence for the channels: 2 rows (Norah N02, Gordon Inf-v-Inf).**
  - All three Norah reproductions run one turn slow (±1).
  - Most Gordon rows miss: the cells they use were solved on Gordon instruments, so his kit is counted twice.

Gates: `py -m wos_sim.backtest` PASS 39/39 (SOURCE 4/4, EVIDENCE 35/35; 279 rows = 39 / 180 / 50 / 10 relative only; output byte-identical to R4b). `py -m wos_sim.regression` ALL GREEN. `py -m pytest wos_sim` 842 passed, 7 skipped, 21 xfailed. `stage6_validate` byte-identical (exit 1, the standing D6 / W6 FAILs). Scoreboard: the old sections are byte-identical; [9] / [9b] are new.

## 2026-10-02 — The army-scale lab battles enter the Type-1 corpus (Stage 8R step R4b); new lab-gate status RELATIVE ONLY

**Data only: no engine, router, display or baseline change.** The owner's older army-scale deterministic lab battles are now
corpus rows, transcribed field for field from their pre-v2 summary files (`wos_sim/data/experiments/exp*.json`,
`wos_sim/data/pvp_ladder_v9*.json`, all unchanged) through the ingestion skill. Unknown values are null and listed in
`_validation.missing`. Each file carries a `PROVENANCE:` note (what was captured, when, what was re-verified); the
corpus row copies it into `provenance`.

- **10 full-panel rows** (`ArmyScale_FullPanel_2026-07/`): exp1, exp2, exp3a, exp4, exp4b, exp4c (clocked by Gordon,
  turns 93–95), exp5, exp7, X1, X2. All are Type 1, 2,000–20,000 troops per side, with both sides' full Stat Bonuses
  panels. They are scored by the unchanged REPRODUCED definition. None reproduces today: the army engine names the
  right winner in all 10 but misses the survivors (and exp4c's turns).
- **10 relative-only rows** (`PvPLadder_v9_2026-07-04/`): the v9 / v9b / v9c battles (9 unique 50/50 rungs plus the
  40/20/40 point; the 6K v 6K battle was run 3x with identical results). No panel was ever captured, so the corpus marks
  them `row_kind: "relative_only"` and stores the R5(a) rule as metadata only. The rule: one strength constant for all
  three ladders, solved from the 10k v 10k rung, which is tagged SOURCE (non-evidence); every other rung is evidence.
  No fitted constant is stored.
- **Lab gate:** new status **RELATIVE ONLY (scored by the R5 acceptance script, not by the absolute definition)**. It is
  checked before any conversion: such a row is never NOT EXPRESSIBLE, never NOT REPRODUCED, never in the ratchet, and the
  facade is not called for it. The Stage 8R scoreboard lists these rows the same way.
- **Retired legacy rows:** `exp1_mirror_20k`, `exp2_mirror_2k`, `exp3a_lancer`, `exp4_inf_vs_lancer`,
  `exp4b_inf_vs_lancer_mueller_updated`, `exp4c_inf_vs_lancer_gordon` and `exp5_inf_vs_marksman` are superseded by the
  v2 rows. `legacy_unverified` was a format tag, never a verdict. `exp3b_lancer` (the Type-2 twin of exp6b) and
  exp6a / exp6b (a Type-2 distribution pair) are listed under `non_type1_records`, not as rows. Corpus 267 → 279 rows;
  the other 259 rows are byte-identical.
- **Leave-one-out sources unchanged:** `stage5_law.derive_from_corpus` and the lab-engine source registries give
  identical values on the new corpus; the new rows enter no cell's source set (every filter needs one unit per side or
  a named lab folder). `--tag-sources` rewrites `lab_baseline.json` byte-identically.
- **Flags for the owner:**
  - exp2: the 2026-07-25 verification note quotes exp1's power loss (-15,924 / -21,000), not exp2's recorded -1,593 / -2,100.
  - exp3a: the source writes "~4205 survivors", and the gate scores survivors exactly (`survivors_marked_approximate`).
  - exp7: the class is inferred from an illegible glyph (`class_inferred`; screenshot check T0).
  - v9: the attacker is written '沃军' in v9 / v9b and '沃草泥的马' in v9c for the same battles.
  - v9: the T10 / T7 Infantry is classified Type 1 (no FC-gated proc; the 3 repeats were identical) pending
    confirmation of its FC.
- **Research validator:** `stage6_validate` now scores exp4c (Gordon kit, one class per side, clocked). B6 and W6 gain
  one row each: the closed form gives 2.1 turns against 93–95 and names the defender (W6 WRONG 3 → 4; that
  research gate already failed before). Its I6 accounting moves from 267 to 279 rows.

Gates: `py -m wos_sim.backtest` PASS 39/39 (SOURCE 4/4, EVIDENCE 35/35; 0 improved, 0 dropped). Lab gate: 279 rows =
REPRODUCED 39, NOT REPRODUCED 180, NOT EXPRESSIBLE 50, RELATIVE ONLY 10 (was 39 / 170 / 58 on 267 rows).
`py -m wos_sim.regression` ALL GREEN; `py -m pytest wos_sim` 819 passed, 7 skipped, 21 xfailed;
`stage5_law` drift print identical.

## 2026-10-02 — Lab battles are answered by the new turn-by-turn lab engine (Stage 8R step R1); the lab gate tags source rows by leave-one-out

**What the user sees: nothing changes.** Every input the deterministic router answers is now computed by
`wos_sim/formula_research/lab_engine` (the measured lab law run turn by turn, Stage 8R step R0) through
`api.predict_lab_battle`, instead of the closed-form `stage5_composition.predict_battle`. Winner, rounds, losses,
p_win, confidence and note are identical on all 265 router inputs (the 99-row snapshot and its count-domain rows,
the 14 lab-law battles, every gate row the router classifies) and on 5,664 synthetic "N Infantry vs one unit"
inputs; pinned by `test_r1_lab_engine_router.py`. The domain is not widened and the display policy is unchanged
(the router's coin-flip band and model-error number stay until step R5, where every display change lands together).

- **Abstain notes:** the abstain reason is read from the independent clocks the note quotes (rule A,
  `lab_engine/bridge.clock_reading`). The engine's two-sided HP-mode battle disagrees with those clocks on 329 of
  the 5,664 synthetic inputs (dealers dying mid-battle); there its verdict is recorded as a provenance flag only.
- **Clock lengths:** a one-direction clock is now computed exactly to its true length by jumping whole periods of
  its per-turn damage (cadences and timed damage-taken cuts); the closed form stopped at 20,000 turns and printed
  20001. 978 of a 3,276-input lab-kit sweep print a different (true) clock number in an abstain note; no forecast
  changes. The +4000 % Ahmose case that took 28 s per call now takes about 1 ms.
- **Provenance:** every router forecast carries the engine's provenance (each cell and rule with its status) in a
  new `Forecast.provenance` field, not serialized. `confident_headline_allowed` (every cell AND rule MEASURED) is
  stored, not yet used by the display; it is False on all 115 router forecasts today.
- **Gatot:** no router answer uses the Gatot shield budget or the fitted S-curve. A Gatot whose copy is unknown (always,
  from a profile) keeps the stage-6.5 rule: a non-Infantry dealer abstains; an Infantry dealer runs the plain law as a
  lower bound and abstains if that clock decides (recorded as a DERIVED rule).
- **Lab gate, source rows (leave-one-out):** a baseline row is SOURCE if it stops reproducing when its cell is
  re-solved without it (or the cell cannot be solved without it); otherwise it is EVIDENCE, whatever the size of the
  cell's source set. Result: SOURCE 4 (H11, the T7 discriminator, v5_R01, v5_R05: each the only row behind its cell),
  EVIDENCE 35. Any dropped row fails the gate; a SOURCE drop can be excused only by a dated `source_drops_accepted`
  entry AND only if that cell's stored value has changed (a better measurement replaced it).

Gates: `py -m wos_sim.backtest` PASS 39/39 (SOURCE 4/4, EVIDENCE 35/35; 0 improved, 0 dropped); `py -m wos_sim.regression`
ALL GREEN; `py -m pytest wos_sim` 814 passed, 7 skipped, 21 xfailed; `stage6_validate` and the Stage 8R scoreboard
identical. Independent evaluation: `wos_sim/formula_research/STAGE8R_R1_EVAL.md` (ACCEPT WITH CONDITIONS; all three applied).

## 2026-10-02 — Army engine: no fudge left in the stat and damage-modifier channels — cuts divide, nothing is squeezed or floored

**Owner ruling, Martin, 2026-10-02: "never apply fudge factors ever, use deterministic algorithms".** Army turn engine (`pvp_turn_engine`, `construct`, `api`) and the display fold (`winprob._joiner_mults` / `joiner_blind_ratio`) only. Untouched: the lab-law files (`stage5_*`, `stage6_*`, `type1_router.py`), `_corpus/`, `prototype/`, the workbook, `golden_baseline.json` lists and counts, `hybrid_win_prob_ex` with its constants and badges. The owner's three decisions: (1) the face-value column is correct for EVERY hero stat row, the proxy rows included (Gatot S2 / Elif S3 ×1.30, Lloyd S2 ×2.5, Sonya S2, Rufus S2, Cara S2: **decided, no code change**); (2) the remaining squeeze on stat cuts is a fudge and must go; (3) the damage-taken stacking is wrong and must be fixed. (2) and (3) are this change; the buff / cut asymmetry of the previous entry is gone.

**What changed, with its status.**

| Channel | Before | After | Status |
|---|---|---|---|
| Enemy stat cuts and self-penalties (every negative hero stat row) on one (side, class, stat) | product of (1 − x), then `mod_gamma` 0.30, floor `stat_floor` 0.4 | ONE divisor, factor 1 / (1 + Σ cuts); no exponent, no floor (the divisor cannot reach zero) | **ADOPTED, not measured** for hero stat cuts. Basis: every cut measured so far is a divisor (panel penalties, `docs/STAT_PANELS_FORMULA.md`; damage-taken cuts, `GAME_RULES.md` §6u). Test E of `EXPERIMENT_SKILL_POOLS.md` (a buff against a cut) is the lab test that decides the form and whether a cut nets against the target's own buff |
| Troop-skill stat rows (Bands of Steel, Body of Light, Flame Charge) | added in the old accumulator, then squeezed | their own factor (1 + Σ rows) at face value | **ADOPTED**; small; no experiment separates this pile |
| Widget + own buff item, RAW ("pools") profile | widget squeezed, then multiplied onto the item pool ((1 + w)(1 + i)) | ADD: (1 + i + w) (construct multiplies (1 + i) into the unit stats, the engine multiplies (1 + i + w) / (1 + i) on top) | **MEASURED** (Health ladder H01–H11, `GAME_RULES.md` §6t) |
| Hero skill pile | face value (previous entry) | unchanged | MEASURED on Health with two captains; joiners, copies, timed rows, A / D / L adopted |
| Damage-taken CUTS on one (side, class, channel) | product Π (1 − x) | ONE divisor 1 / (1 + Σ x) | **MEASURED** up to x = 0.40: Ahmose ladder AV01–AV03 (levels 1–3; the literal 1 − x is rejected by 11 turns), Wu Ming recheck (`dt_pooled_divisor_wuming_20261002.py`: pooled worst error 0.7 %, product 4.8 %), Eleonora's two cuts (H01–H10). Ahmose levels 4–5 (−55 %, −70 %) are PRESUMED. Copies of one timed / chance skill still share ONE status |
| Damage-dealt CUTS (the enemy's damage dealt) | product | the same divisor, in their OWN channel (never merged with damage taken) | **ADOPTED** by the same reasoning, unmeasured |
| Damage dealt / damage taken INCREASES ("+x damage", "target takes +x more") | product | **unchanged** (product) | unmeasured (Test C) |
| A row of −100 % or more (Reina S2's dodge, stored as damage taken −100 % per proc; the only one in the catalog) | product → ×0 | stays ×0: a NEGATION of the hit, not a cut (`_cut_split`) | structural. The divisor was measured only to x = 0.40 and would turn a dodged hit into a half hit; the next-largest cut is Ahmose S1 at −70 % |
| `mod_gamma` | 0.30 on stat rows and on the legacy DD / DT modes | **unused on the production path**; kept ONLY because the non-default `modifier_stacking` modes "legacy" / "dt_multiplicative" still read it (its comment says so) | — |
| `stat_floor` | 0.4 | **deleted** (nothing reads it; the divisor cannot reach zero) | — |
| Display fold (`_joiner_mults`, `joiner_blind_ratio`) | stat cuts, self-penalties, damage-taken and damage-dealt cuts as products; a widget multiplied the item pool | the same forms as the engine: cuts add inside one divisor per (side, class, stat) / per channel, copies of a passive cut add per copy, a widget adds to the item pool; increases stay a product | follows the engine |

The net factor of a channel is (today's product of the increases) / (1 + sum of the cuts); of a stat: (1 + widget + item) × (1 + Σ hero increases) / (1 + Σ cuts) × (1 + Σ troop rows). All piles are sums: the order rows arrive in no longer matters anywhere in the stat channel (the old accumulator's order dependence is gone with it). The default `modifier_stacking` "multiplicative" and the "dt_multiplicative" mode both use the new damage-taken form; "legacy" keeps additive-sum-then-`mod_gamma` for DD / DT, and its STAT channel lost the exponent and floor too. Implementation: `_Mods` holds `skill_stat`, `special_stat`, `cut_stat`, `troop_stat`, `item_stat` and the `*_mult` (increases) / `*_cut` (cuts) pairs per channel; accessors `stat_increment`, `dd_factor`, `dt_factor`; `_cut_split` sorts a row by sign; `_stat_multiplier(mods, side, troop, stat)` has no squeeze parameter; `construct.build` hands the pool a raw profile already multiplied into its units as the engine params `a_item_pool` / `d_item_pool` (empty for a scouted / final panel; a new profile-derived engine param, not a tunable).

**Who is affected — worked numbers.** Every battle with a cut, a troop-skill stat row, or (raw profiles) a widget beside an item.
- A −25 % enemy Attack cut (Elif S1, Ursar S1): ×0.917 → **×0.80**. Two of them: ×0.842 → ×0.667. Hendrik −25 % Defense, Cara −20 % Lethality (×0.935 → ×0.833), Vulcanus S3 −60 % Defense (×0.760 → ×0.625), Rufus S3 −50 % Lethality (×0.812 → ×0.667).
- Seigel S2 (own Infantry Attack −20 %): ×0.935 → ×0.833; with an enemy Elif cut on the same stat ×0.858 → ×0.690 (1 / (1 + 0.20 + 0.25)).
- **The buff / cut asymmetry is gone:** a +25 % buff is ×1.25 and a −25 % cut ×0.80, exact reciprocals; they cancel (the previous entry had ×1.25 against ×0.917).
- Two 20 % damage-taken cuts: 0.64 → **0.714**; three −25 % (Wu Ming ×3, Normal): 0.422 → 0.571; Ahmose S1 level 5 on Infantry: **0.30 → 0.588** (levels 1–4: 0.90 → 0.909, 0.75 → 0.80, 0.60 → 0.714, 0.45 → 0.645). The Wu Ming ×3 + Estrella S3 immunity cliff of the legacy mode (four quarter cuts summing to −100 %) is a ×0.5 in the default mode, never zero.
- Troop rows at T11 / FC10: Body of Light II +6 % Defense ×1.018 → ×1.06; Bands of Steel +10 % ×1.029 → ×1.10; Flame Charge II +6 % Attack ×1.018 → ×1.06.
- Raw profile, widget +15 % beside an item +20 %: 1.38 → 1.35 (−2.2 %, the "+3 %" of gap (4) of the previous entry).
- Display: Wu Ming ×3 joiners' toughness 2.37 → 1.75; Seigel's captain fold 0.80 / 0.65 → 0.833 / 0.741 (own Infantry Attack, the enemy's Lancer / Marksman Attack).
- Not affected: lineups whose rows are increases only or nothing (bit-identical to a73a517, pinned: `dd_only`, `plain`); a dodge (×0 on the classes that rolled it); the lab router, `stage6_validate` (byte-identical output), the corpus, every Type-1 law result.

**Gates, measured per stage** (before = HEAD 37abf73; D1 = the stat channel only; D1 + D2 = plus the damage channels). `py -m wos_sim.backtest` G12 / `py -m wos_sim.regression` / `py -m wos_sim.formula_research.stage6_validate` / `py -m pytest wos_sim -q`:

| Stage | G12 winners (baseline 7) | Regression | `stage6_validate` | pytest on the UNCHANGED old tests |
|---|---|---|---|---|
| before (37abf73) | 8 / 13, PASS | ALL GREEN | 11 PASS + the two standing FAILs (D6 / W6) | 607 passed, 7 skipped, 21 xfailed |
| D1 (stat channel) | **9 / 13, PASS** (RAW_04 and RAW_05 now read right; informational "IMPROVED" line, not acted on) | **FAIL: "turn engine ranks anchors A1–A4" (A4: D wins at 30 turns; A1 8t, A2 14t, A3 21t, A5 13t)** | byte-identical | 11 failures (+ the pile test file cannot import: it read the deleted `stat_floor`) |
| **D1 + D2 (landed)** | **9 / 13, PASS** | **ALL GREEN** (A1 8t, A2 13t, A3 20t, A4 A at 21t, A5 12t) | byte-identical | 81 failing items on the old tests (18 test functions, 61 of the items are per-turn sub-cases of one Aisling test): every one an expectation of the old arithmetic, listed below |
| final tree | 9 / 13, PASS | ALL GREEN | byte-identical | **622 passed, 7 skipped, 21 xfailed, 0 failed** (+15 passing tests) |

D1 alone fails the A1–A4 ranking line (A4 flips to the defender, as it did before the previous entry); D2 restores it. D1 + D2 is the stage landed because it is the largest and the only one whose gates all pass. No locked battle regressed, no new entry in `silent_miss_baseline`. **RAW_03 is the one honesty regression:** it displayed 0.250 flagged (coin flip) and now displays **0.000 directional** (branch `decisive_agree`, no badge) while the real winner is own. It was already a miss and is already in `silent_miss_baseline` (list untouched), so the gate cannot call it new — but a flagged coin flip became an unflagged confident-wrong number: with cuts as divisors the strength index and the simulation now AGREE, decisively, that the real winner loses. Not tuned, not hidden.

**Per anchor, before / D1 / D1 + D2** (n = 200, seed 4471; the gate's n = 25 reads the same 9 winners):

| Anchor | Real (own) | Sim own-win rate | Median turns | Displayed win%, badge |
|---|---|---|---|---|
| T12_01 | win | 1.000 / 1.000 / 1.000 | 9 / 9 / 8 | 0.750 / 0.691 / 0.691, coin flip throughout |
| T12_02 | win | 1.000 / 1.000 / 1.000 | 12 / 13 / 13 | 0.750 / 0.750 / 0.750 |
| T12_03 | win | 1.000 / 1.000 / 1.000 | 24 / 23 / 20 | 0.500 / 0.574 / 0.574 |
| T12_04 | win | 1.000 / 0.995 / 1.000 | 26 / 22 / 19 | 0.721 / 0.721 / 0.721 |
| T12_05 | loss | 1.000 / 1.000 / 1.000 | 8 / 9 / 9 | 0.750 / 0.750 / 0.750 |
| RAW_01 | loss | 1.000 / 1.000 / 1.000 | 11 / 14 / 12 | 0.574 / 0.574 / 0.574 |
| RAW_02 | win | 1.000 / 1.000 / 1.000 | 8 / 9 / 8 | 0.750 / 0.750 / 0.750 |
| RAW_03 | win | 0.000 / 0.000 / 0.000 | 8 / 8 / 8 | 0.250 coin flip / **0.000 DIRECTIONAL** / **0.000 DIRECTIONAL** |
| RAW_04 | loss | 0.390 / 0.120 / 0.000 | 45 / 39 / 22 | 0.250 / 0.397 / 0.279, coin flip |
| RAW_05 | loss | 0.375 / 0.340 / 0.010 | 35 / 33 / 23 | 0.279 / 0.397 / 0.368, coin flip |
| RAW_06 | win | 1.000 / 1.000 / 1.000 | 9 / 10 / 10 | 0.691 / 0.721 / 0.662 |
| RAW_07 | win | 0.000 / 0.000 / 0.000 | 14 / 18 / 16 | 0.368 / 0.338 / 0.338 |
| RAW_08 | win | 1.000 / 1.000 / 1.000 | 11 / 13 / 13 | 0.750 / 0.750 / 0.721 |

Scenario_1 (own 0 joiners vs 4) displays 0.325 flagged (0.275 before, 0.25 at D1): the strict xfail of the previous entry (`test_no_joiners_vs_four_is_an_underdog_not_a_coinflip`, assertions unchanged) stays an expected failure; only the number in its reason changed. `test_headline_varies_with_formation_and_joiners`, which failed at D1 (all five formations read 0.5), passes at D1 + D2; `test_headline_monotone_in_own_troops` passes at both. No display-layer guard was weakened.

**Existing tests whose expectation changed, and why** (no tolerance loosened, no guard deleted):
- `test_joiner_mults.py` (5 tests): the Damage-Taken fold pinned the product form (Wu Ming ×3 = (1/0.75)³ = 2.37, a 1/0.70 skills fallback, 1/(0.9 × 0.8), …); a cut now adds into one divisor, so 1 + 3 × 0.25 = 1.75, 1.30, 1 + 0.10 + 0.20, 1.25. The channel rule (which rows count for a normal hit) is unchanged.
- `test_modifier_stacking.py`: `test_dt_composes_multiplicatively` three −25 % rows: 0.75³ − 1 → 1 / 1.75 − 1 (and the old product is now asserted NOT to hold); `test_legacy_is_byte_identical` frozen cliff hold 1.00 → 0.96 (n = 100, seed 4471): the stat channel has no exponent and no floor in the legacy mode either, so the legacy cliff (Normal damage taken summing to exactly −100 %, damage × 0) is intact but 4 of 100 runs no longer hold; the multiplicative modes still read 0.00.
- `test_per_attack_effects.py`: the three "no change without Mia / Flora / Reina" fingerprints re-recorded (second time, comment added): every lineup carries cuts, so the batch outcomes move; the dice, statuses and trigger streams are the same; the dodge tests pass unchanged.
- `test_pvp_turn_engine.py` (7 tests): `mods.stat` no longer exists (cuts live in `cut_stat`: Vulcanus S1 0.20, Seigel S2 0.20 / 0.35, Ursar S1 0.25); the QA-named rows read Elif S1 −0.25 → 1/1.25 − 1 and Cara S1 −0.20 → 1/1.20 − 1; Ursar S2's enemy-Defense cut −0.30 → 1/1.30 − 1 (two tests); Aisling S2's enemy damage-dealt cut 0.70 → 1/1.3 (read through the new `dd_factor`); Seigel S3's damage-taken cuts 0.75 / 0.70 → 1/1.25 / 1/1.30 (the signed sums the legacy modes read are still pinned).
- `test_stat_skill_piles.py`: the "unmeasured kinds identical to HEAD" pins (six lineups × three tests, values recorded from a73a517) are replaced: `dd_only` and `plain` stay pinned against a73a517 (increases and nothing are unchanged, bit for bit); the other four lineups' pins are replaced by arithmetic through the real code path — one cut, two cuts, a buff with a cut, a buff cancelled by an equal cut, a self-penalty beside an enemy cut, a timed cut over a permanent one, order independence, no floor, troop rows, widget + item, two damage-taken cuts, Ahmose L1–L5, a damage-dealt cut in its own channel, increases unchanged, the dodge, `mod_gamma` unused by the default mode, `stat_floor` gone, the per-turn rebuild keeping every pile; the product-form and floor tests are replaced by their divisor forms; the display-fold tests (Seigel S2 0.80 / 0.65 → 1/1.20, 1/1.35; two joiner cuts 0.5625 → 1/1.5) follow. Every measured-law test (the Health ladder factor, the H11 → H10 interval, the strict xfail replay) is kept as it was. Mutation-checked: 25 deliberate breakages (cuts as products in the stat / DT / DD channels and in the display, the squeeze or floor back, troop rows joined to the hero pile or dropped, widget multiplying the item pool, the item pool not handed over or handed to a scouted profile, increases divided, the dodge turned into a cut, DD merged into DT, a pile lost in the per-turn rebuild, `mod_gamma` read by the default mode, copies multiplying instead of adding) — **25 of 25 killed**.
- `test_winprob_joiners.py`: the strict xfail's reason now says 0.325 (assertions unchanged).
- `wos_sim/fit_turn_params.py`: the `stat_floor` entries of its search grid and docstring are removed (the key is gone); `mod_gamma` there reaches only the legacy modes.

**Still fitted, not measured** (the army engine after this change; none was changed):
- `K_skill` 0.15 (`TURN_PARAMS`): scales every hero damage-skill packet. Its stated basis — "real skill-attributed kills are ~7 % of casualties" — compares the report's skill Kills with ALL casualties, while a report's Kills are Losses + Injured (about 35 % of casualties), so the basis has to be re-derived before the value can be called measured.
- `q_def` 0.7 (a beast-fitted compression of the defence-side denominator, anchor A4); `def_k` 0.45 with `def_ed` 1.0 (the defender's per-capita scale, the A4 lock; "pure fudge" in the 2026-07-09 audit, `GAME_RULES.md` §4); `rate` 168 and the kernel constants of `farm_engine.BEST_PARAMS` (beast-fitted); `fire_mode` "start" is a structural choice from the anchors.
- The display layer's `DAMP` (0.5, from `NEAR_EVEN_HIT_RATE` 0.75 of 15 of 20 labelled battles), `BAND` 0.20, `K_SLOPE` 10 and the stability sweep: chosen / measured on the golden set, not derived from a game rule (`winprob.py`, `CLAUDE.md` rule 4).
- `mod_gamma` 0.30 survives only inside the non-default modes of `modifier_stacking`.

**Known gaps and things this change did not do.** (1) Only Health is measured for hero skills; the cut divisor for HERO STAT cuts is adopted (Test E decides). (2) The troop-skill stat rows now act at face value but their RECEIVER mapping is the pre-existing one (Body of Light's "Infantry Defense +4 / 6 %" is applied to every own class, Bands of Steel's "Defense against Lancers" to the own Lancers): at face value that mapping matters about three times more than under the squeeze; checking it against the game text is its own task. (3) A panel-level enemy penalty of a RAW profile (`debuffs_on_enemy`, applied as 1 / (1 + pen) in `construct.effective_stats`) and a hero cut are two divisors, not one pooled divisor; no profile the browser sends carries `debuffs_on_enemy`. (4) The legacy `assemble` / `skills.py` path (not reachable from `server.py`) keeps its old arithmetic. (5) `golden_baseline.json::engine_params_at_baseline` still lists `mod_gamma` / `stat_floor` as the 2026-07-08 snapshot (a record, not read by any code; the file's lists and counts are untouched by instruction). (6) The engine still does not replay the lab battles; levels, the Gatot S2 shield and Patrick S2 stay as stated two entries below. (7) T12 per-turn multipliers (`t12.side_mods`) are a separate channel and were not touched.

## 2026-10-02 — Lab law: the deterministic router decides H10 and H11, gives the target's death clock for H01–H09 and AV01–AV03, and calls no winner there (skill levels, three hero kits, one measured cell, a linear count rule)

**Law layer only (owner decision, Martin, 2026-10-02: "the engine calcs should mirror exactly what our experiment purports").** `type1_router` (the Stage-6.8 deterministic path in `api.predict`) is extended for the lab battles of `Health_Eleanora_Patrick_2026-10-01` and `Ahmose_ViperFormation_2026-10-02`. **Of the 14 battles it ANSWERS two (H10, H11: winner and turns). For the other twelve it gives the TARGET's death clock inside an abstain note (H01–H09 within 2 turns, AV01–AV03 within 1) and calls no winner.** The army turn engine (`pvp_turn_engine`, `construct`, `winprob`) is untouched: it still ignores skill levels and still does not replay these battles (`test_stat_skill_piles.py::TestEndToEndReplayOfTheHealthLadder` stays a strict xfail, its reason says the lab domain is answered by the router). Every sentence below says MEASURED, SUPPORTED or PRESUMED.

**What changed.**
1. **Skill levels.** `SideProfile.hero_levels = {hero: [skill 1, 2, 3 level]}` (int 1–5 or null). Optional and additive: absent = nothing read, nothing changes (`profile_to_dict` omits the key, `validate` checks it only when present, `ENGINE_INTERFACE.md` §10). Read by the router only; the army engine ignores it (its catalog rows are level 5).
2. **Hero kits** (`formula_research/stage6_lab_kits.py`), read from ANY class slot, Infantry deployments only: Eleonora S1/S2/S3, Patrick S1, Ahmose S1. Health skills ADD in one pile that multiplies the panel (MEASURED between two captains' skills, `GAME_RULES.md` §6t). A damage-taken cut x passes 1/(1+x) (MEASURED to x = 0.40: Ahmose AV01–AV03, the literal 1−x form is rejected by 11 turns; MEASURED 0.08 always-on: Eleonora S2), on a per-turn schedule: Ahmose 2 turns in 5, first trigger on turn 4, counter floor((turns+1)/5) (MEASURED: 53/55/57 here, 134/141 in the 2026-09-29 ladder); Eleonora S3 20 % for 2 turns every 5 attacks, counter floor(turns/5) (MEASURED). **Cuts active on the SAME turn add inside ONE divisor — SUPPORTED by two independent ladders, but the reading was CHOSEN after seeing H01–H10:** Eleonora's two cuts (the pooled reading fits H01–H10 to ≤ 2 turns, one divisor per cut +3 to +6; the cell was taken from H11, the one battle with no cut) and the Wu Ming ladder of 2026-09-11 (captain + joiner, five rungs, permanent cuts only; observed 1.143 / 1.085 / 1.123 / 1.044 / 1.036, worst error pooled 0.7 %, one divisor per cut 2.4 %, the product of (1−x) 4.8 %; `dt_pooled_divisor_wuming_20261002.py`, `GAME_RULES.md` §6u). A timed cut covers its trigger turn and the next (PRESUMED: the counts cannot tell it from "the two turns after", ≤ 1 turn). **A level the profile does not record, or that no recorded battle exercised (measured: Eleonora 4/4/4, Patrick S1 1 and 2, Ahmose S1 1/2/3), DECLINES the input — never filled in.** The heroes' OFFENSE skills (Eleonora S2 Marksman / S3 damage dealt, Patrick S2, Ahmose S2/S3) are NOT modelled; they shorten their own side's clock, and that clock is used twice: as the REVERSE clock of a winner call when the lab hero is on the LOSING side, and as the ANSWERED turn count when it is on the WINNING side (the winner's clock is the loser's death turn). Item 5 guards both.
3. **One measured cell** (`stage6_tables.PAIR_CELLS`, NOT in `G_W`, so T8/T9 dealers and every other caller keep the T6-anchored extrapolation): G_w for a T10 FC2 Infantry dealer with Gatot 3/2/2 against ONE ordinary T9 Infantry = **16.658**, band [16.587, 16.730], status `measured_pair`. The joint feasible band over all eleven H battles under the pooled-divisor reading is EMPTY by 0.0024 (H03 needs > 16.6411, H10 needs ≤ 16.6387: inside the panels' 0.1-pp print rounding), so the cell is taken from H11 alone (no skill on either side: its band does not depend on any composition reading), value = band midpoint (the T7 cell's convention). H01–H10 are therefore OUT-OF-SAMPLE tests of the Health-pile and cut readings: the facade gives +0 to +2 turns. The old extrapolation, 20.69, overshoots all eleven by ~25 %. Tier, FC2 and the G_w × G_l factorisation are NOT separable (these are the only T8+ dealer battles in the repo). The router opens the Infantry tier ceiling for exactly that pairing (dealer fc 2, Gatot levels recorded as 3/2/2, one ordinary FC1-table T9 target) and nothing else.
4. **Count.** `predict_battle(count_law="linear_unless_gatot")` (the router passes it; the validators leave the default): N units of one single-class target that is not Gatot-led die at ceil(k × t_unit) — MEASURED on the five hero-less 1-vs-N corpus rows (FarSeer 1v18 ×3, A04, N01: obs/linear 0.999–1.001, the tanking factors predict 0.62 to 0.68) and AV01–AV03 (pool 4 × 63.676 = 254.70 vs the fitted 254.00–254.43, +0.1 to +0.3 %). The sequential-tanking factors stay for Gatot-led targets (their only source). The router accepts a non-Gatot-led Infantry side of 2–18 units facing ONE enemy unit (18 = the largest measured) **for its death clock only**.
5. **No validated winner without a supported reverse clock** (`type1_router._unsupported_winner`; QA 2026-10-02 MAJOR-1). The router abstains, with both clocks in the note, when (a) the WINNING side has several units (`count_dealer_clock_unvalidated`: sqrt(N) dealer pooling was measured on winners only); (b) the LOSING side has several units (`loser_clock_unsupported`: the call rests on that same pooling, which `stage6_tables` records as LINEAR in the Gatot-shield regime — under it the AV01–AV03 reverse-clock margins fall to 1.15 / 1.10 / 1.06× and N01 and FarSeer 1v18 flip; the attacker's wins there are right only because of the Gatot shield, which the law does not model); (c) the WINNING side carries a lab hero (`winner_offense_not_in_clock`: its offense skills are not in the law and the answered turn count is its own clock; QA round 3: a winning Ahmose [1,5,5] or Eleonora [4,4,4] had been "validated" with S2/S3/S3 missing from the count); (d) the LOSING side's lab-hero offense levels are not recorded (`loser_offense_unrecorded`: Ahmose S2 / S3 in AV01–AV03, up to ×4.0 offense at the catalog maximum); (e) the levels are recorded but the law's clock margin does not exceed the largest offense multiplier those skills could give at them (`loser_offense_could_close_gap`; ladders from the hero catalog rows `skill_display/hero_skills.json`: Patrick S2 ×(1 + 0.05 L), Eleonora S3 ≤ ×(1 + 0.05 L), Ahmose ×(1 + 0.20 L2)(1 + 0.12 L3)(1 + 0.05 L3); QA round 3: a losing Ahmose [1,5,5] at margins 1.18× and 2.35× had been "validated"). The guard is a comparison, not a model: it only turns a validated answer into an abstain and never changes a clock. **Why abstain and not the existing `coin_flip` tier:** that tier is p = 0.5 with the wording "a near-even race (clock gap ≤ 10 %) … a coin flip either side can take", which describes a close clock gap; these cases have a 2× gap the law cannot certify, so labelling them near-even would assert something the law did not compute (and `CLAUDE.md` rule 4 forbids touching the badges). H10 / H11 (one unit per side; no lab hero on the winning side; the loser's offense levels recorded and bounded — Patrick S2 level 1 = ×1.05 against a margin of 9.4 — or no hero) stay "validated". An Infantry dealer with a hero facing a Gatot-led unit (H01–H09) stays `gatot_kit_unmeasured_inf_dealer`, as before; no shield model.

**The 14 battles through the production facade (`api.predict`, profiles built from the report JSONs with the recorded levels; `test_lab_law.py`).** 2 decided, 12 clock-only, 0 wrong winners:

| Battle | Observed | Router answer | Residual | Winner |
|---|---|---|---|---|
| H10 | 128 | decided: attacker wins at 129 | +1 | right, validated |
| H11 | 117 | decided: attacker wins at 117 | 0 | right, validated |
| H01–H09 | 605 / 719 / 788 / 820 / 879 / 916 / 956 / 995 / 1035 | abstain; defender-death clock in the note 606 / 720 / 788 / 821 / 880 / 917 / 957 / 997 / 1037 | +1 / +1 / 0 / +1 / +1 / +1 / +1 / +2 / +2 | not called (strict xfail: the law's naive clocks name the defender, 281 → 223; the Gatot shield ladder is not fought) |
| AV01 / AV02 / AV03 | 264 / 277 / 287 | abstain `loser_clock_unsupported`; defender-death clock in the note 265 / 277 / 288 | +1 / 0 / +1 | not called (strict xfail: the losing side has 4 units; Ahmose S2 / S3 unrecorded) |

Tolerance held: ±1 turn on the two decided battles and the AV clocks, ±2 on the H01–H09 clocks (whole-turn counts, constants frozen to 3–4 decimals, panels printed to 0.1 pp, the cell taken from H11's band, the cut-window convention). The H10 winner call is checked, not presumed: Patrick's S2 (Attack +5 % at the recorded level 1, not modelled) is bounded at ×1.05 by the catalog ladder and the reverse-clock margin is 9.4×.

**What the user sees on an abstain.** The facade falls through to the ARMY turn engine, exactly as for any matchup outside the router's domain; the clock is only in the note. For H01–H09 that forecast is a flagged coin flip with p(win) 0.50–0.72 and median battle length 65–96 turns against 605–1035 observed (n = 200, seed 0); for AV01–AV03 it is a flagged coin flip at 0.75 with 12 turns against 264–287. So for 12 of the 14 battles the browser/API shows the army engine's (wrong) numbers with the law's clock as text. This is not a regression (those matchups were declined before); it is what "no winner called" costs until the Gatot-shield ladder is fought and the army engine is fixed.

**The browser does not send `hero_levels`** (`prototype/index.html` is untouched). Until the UI sends levels, the lab domain is reachable only through the API (`POST /api/predict` with `hero_levels` in the profile, tested over HTTP in `test_lab_law.py::TestOverTheWire`); a browser profile carries no levels, so the router declines every lab-hero input from it and nothing changes for the UI.

**[DECIDED 2026-10-02, later: the pooled divisor is implemented in the army engine, see the entry above.] Open owner decision — the army engine's damage-taken stacking.** `TURN_PARAMS["modifier_stacking"] = "multiplicative"` (`pvp_turn_engine`, set 2026-09-16 on the Wu Ming rungs) still implemented the product of (1 − x_i), the form `GAME_RULES.md` §3 called MEASURED. The Ahmose ladder (a single cut divides), Eleonora's overlapping pair and the Wu Ming recheck (the pooled divisor 1/(1 + Σx) fits its five rungs to 0.7 %, the product to 4.8 %) all point at the pooled divisor. **NOT changed here** (army engine out of scope; it needs gate G12 and the checklist); §3's sentence is marked superseded in `GAME_RULES.md`.

**Nothing that was served before moved.** 99 corpus rows were handled by the router at HEAD 5a0a671 (46 answered, 53 abstained): all 99 reproduce the same classification, answer, p_win, confidence and note (snapshot recorded from HEAD's own code, `tests/router_head_snapshot.json`; 99 parametrized tests). `stage6_validate` output is byte-identical (11 PASS + the two standing FAILs D6 / W6). Rows the count rule newly opens (law before = the tanking path the validators use; after = the router, which now gives a death clock and no winner): FarSeer 1v18 T6 beast clock 336 → **487** (obs 486; −30.9 % → +0.2 %), N01 174 → **281** (obs 281; −38.1 % → 0.0 %); A04's clock 459 vs observed 458, the 1v18 T2 row 1257 vs 1255, the T1 +32.7 L +53.2 H row 1413 vs 1411 (the rows whose obs winner is the defender, capped at 1500, are not clock tests). The router rejected all nine before; none now answers a winner.

**Declined, stated plainly.** T8 / T9 dealers, other T10 pairings, FC3+, Eleonora / Patrick at any level but the measured ones, joiners and multiple copies of these heroes, lab heroes beside Gatot / Vulcanus / Seo-yoon, anything not Infantry. **Not mirrored:** the army engine (levels ignored, Gatot S2 shield, Patrick S2, single-troop clock 9–13× too fast, product-form damage-taken stacking); every winner of the 12 clock-only battles; Ahmose S2/S3 offense; Ahmose levels 4–5 (PRESUMED −55 % / −70 %); the joint H01–H11 band (empty by 0.0024).

**Gates.** `py -m wos_sim.backtest`: 8/13 winners (baseline 7), VERDICT PASS, output identical to HEAD. `py -m wos_sim.regression`: ALL GREEN. `py -m pytest wos_sim -q`: 607 passed, 7 skipped, 21 xfailed, 0 failed (+219 passing in `test_lab_law.py`; +7 skipped = rows of the new count domain that the rejected-rows guard hands to its own test; +17 strict xfails = the 9 H01–H09 winner calls, the 3 AV winner calls and the 5 count-domain winner calls) (388 passed / 4 xfailed before). `stage6_validate`: output identical before and after. Mutation checks (each caught, `TestMutationChecks`): literal 1−x divisor, one divisor per cut, tanking factors on a hero-less target, the old extrapolated G_w, the Health pile dropped, the winner guard removed, the loser-offense bound removed, the winner-offense guard removed. QA round 3 probes (T6, one unit per side, through `api.predict`), before → after the offense guards: loser Ahmose [1,5,5] at margin 1.18× and 2.35×, winner Ahmose [1,5,5], winner Eleonora [4,4,4] and winner Ahmose [1, unrecorded, unrecorded] were all `deterministic_law` / `validated`; all five now abstain (`loser_offense_could_close_gap` ×2, `winner_offense_not_in_clock` ×3) with both clocks in the note.

## 2026-10-02 — Engine: hero stat skills add in ONE pile per stat, at face value, outside every panel (Health ladder H01–H11)

**Engine plus display layer (owner decision, Martin, 2026-10-02: "make the engine fix through the gate — the engine calcs should mirror exactly what our experiment purports").** Eleven deterministic lab battles (`wos_sim/data/experiments/Health_Eleanora_Patrick_2026-10-01`, H01–H11) measured how a hero's stat skill, a widget and a buff item combine. The law (`GAME_RULES.md` §6t, §2): effective stat = TierBase × (1 + standard pile) × (1 + widget + items) × (1 + the SUM of every hero's skill increases on that stat). The displayed panel (scout, battle report, the browser's Final Stats) carries the first two factors; hero skills — captains' included — are in no panel. The LAW, with one fitted constant, fits all nine ladder clocks within 0.7 turns (the engine does NOT yet replay those battles end to end - see "What mirroring the lab battles still needs" below); Patrick alone (H11 → H10) moved the clock ×1.094 where the law predicts ×1.10 (the counts allow 1.0855–1.1034).

**What was wrong (four things in the shipped engine).**
1. One accumulator per (side, class, stat) mixed a running product (hero rows) with a running sum (widget and troop-skill rows), so the result depended on the order the rows arrived in, and two heroes' +25 % made +56 %, not +50 %.
2. `mod_gamma = 0.30` compressed the whole composed stat multiplier, so a +20 % Health skill delivered +5.6 % (×1.2^0.3). The lab clocks need the full ×1.20.
3. A `panel_is_final` profile dropped every CAPTAIN's Friend stat row ("the panel already contains it"). It does not. That assumption dates from 2026-07-07 (`ENGINE_REBUILD/05_ANCHOR3_AMANDA_OMAR.md` L1, justified by one anchor) and was already contradicted by `GAME_RULES.md` §6g ("Hero SKILLS never appear in the panel"). The browser, all 13 golden anchors and most saved scenarios send a final panel, so Gatot S1, Hank S1, Viveca S1, Estrella S2, Seigel S1 … were silently missing from every captain's kit on the live path.
4. The displayed-win% fold multiplied stat rows per joiner and per copy, and ignored captains.

**What changed.**
- `pvp_turn_engine._Mods` keeps three running numbers per (side, class, stat): the SKILL pile (sum of every positive Friend hero stat row — captains and joiners, every copy, timed rows while they are up), the SPECIAL pile (sum of widget rows; raw profiles only, a panel already holds them) and the old accumulator for everything the ladder did not measure. `_stat_multiplier` composes them: skill pile at face value × `max(stat_floor, (special × old accumulator) ** mod_gamma)`. The two piles are sums, so they do not depend on the order rows arrive in; the old accumulator is unchanged and keeps its old order dependence wherever it mixes a product (cuts) with a sum (troop-skill rows).
- Enemy stat CUTS (Foe rows), hero self-penalties (Seigel S2) and troop-skill stat rows (Body of Light, Flame Charge, Bands of Steel) keep their arithmetic exactly: cuts compose as a product of (1 + amount), troop rows add, same call order, same `mod_gamma` compression, same floor. T12 skills have no stat rows. (A captain's own penalty on a final panel is the one change in effect: the old suppression dropped it, so Seigel S2's −20 % Infantry Attack now applies there.) Proved by `test_stat_skill_piles.py` against values recorded from HEAD `a73a517`: the accumulator is bit-identical, the delivered multiplier equals HEAD's formula, and whole battles on joiner-cuts-only, troop-stat-only, damage-dealt-only, damage-taken-only, cuts + troop and hero-free lineups (3 seeds each) are identical to the last digit.
- Captain suppression removed (`SkillDef.suppress_own_stat_passives`, `_should_suppress_own_stat_passive`, the `_make_hero_skill` argument). Callers of `panel_is_final` checked one by one: none folds a captain skill into its panel (below), so no per-caller exception was needed.
- `winprob._joiner_mults` (display fold): stat increases add per (side, class, stat) across heroes and across copies, captains' stat skills are folded in, enemy cuts and self-penalties keep their product, damage-dealt / damage-taken rows are untouched (and captains' are still not folded). Companion change `winprob.joiner_blind_ratio` (used by `api.predict`): the "joiner share" of the decisive-disagree branch still means JOINERS removed — the troops keep the captains' skills, because the simulation applies those. Without it the captains inflated the joiner share and the headline fell as own troops rose (0.81 → 0.67 across x1.0–x1.3 on Gen15_50_10_40, breaking `test_headline_monotone_in_own_troops`). `hybrid_win_prob_ex`, its constants, the branch rules and every badge are untouched; `winprob_calibration.json` not regenerated.
- Docs: `GAME_RULES.md` §2 (corrected: skills are a third pile, never in a panel) and §6t (H10/H11 follow-up, engine status), `docs/STAT_PANELS_FORMULA.md` §2 (battle-time layer), `ENGINE_INTERFACE.md` §7, `docs/HERO_KITS.md` (Eleonora, Patrick), `CONTEXT_INDEX.md`, `EXPERIMENT_SKILL_POOLS.md` status.

**Callers of `panel_is_final` — does any fold captain skills into its panel? No.**
- `prototype/index.html:4291–4302` `buildProfile` sends `panel_is_final: true`; `computeFinalPanelPct` (`:4224–4234`) builds the panel from the entered base panel, the lead hero's GENERATION stats (`heroStatPct`), Max Gears, then items / pets / widgets / enemy penalties (`applySpecialsPct`, `:4218`); in scouted mode it returns the user's pasted panel as is. No expedition skill anywhere; `ENGINE_INTERFACE.md` §7 documents exactly that formula. (Nothing in the UI text claims otherwise.)
- `wos_sim/normalize_reports.py:104` (the 13 golden anchors: the battle-report / scout panels of real games — and the game's panels carry no skills: Patrick as a captain moved the clock but not one Health row; Eleonora's panel equals the no-hero panel plus her card and gear; `docs/STAT_PANELS_FORMULA.md` §6: the U block of the 2026-08-05 captures is exactly hero card + gear to 0.06 pp although that trio's captains, Hank / Estrella / Viveca, carry stat skills).
- `wos_sim/anchor_eval.py:56` (real-report panels), `wos_sim/backtest.py:63` and `formula_research/calibrate_winprob.py:103` (no heroes), the saved `Scenarios/*.json` (UI exports), `construct.py:158` (it only skips the symmetric-panel relayer).
- `predictor/skills.py:34, 75` (legacy path) — see below.

**Legacy path (`skills.py`, `assemble._route_effect`).** Production always runs `engine="turn"` with `apply_legacy_skills=False`: `server.py` passes the constant `DEFAULT_ENGINE_PARAMS = {"engine": "turn"}` to `api.predict` and `api.battle_timeline`, the request models carry no `params`, and the shell mounts that same app. The legacy path is reachable only from tests and calibration harnesses (`anchor_eval.py:152`, `test_construct.py`, `test_kernel.py`, `test_skills.py`, any `api.predict(params=None)`). Left unchanged on purpose (including its own captain suppression, now annotated in `skills.py`): a dead path is not half-changed.

**Who is affected — and who is not.** Every battle with a hero that has a positive stat skill: captains' skills now count (they never did on the live path) and every hero's skill, captain or joiner, is worth its face value instead of its fifth root (+25 % Attack was +7 %). Several skills on one stat add instead of multiply (two +25 % = +50 %, was +56 %). What is MEASURED: two different CAPTAINS' passive Health skills add (Eleonora S1 + Patrick S1), beside one widget and one buff item. What is ADOPTED on the same rule, not measured: joiners, copies of one skill (four copies of a +25 % joiner = +100 %, was +144 %), timed rows, and Attack / Defense / Lethality skills.
- **Rows that are known mis-encodings now act at face value** (QA 2026-10-02, reproduced here). Gatot S2 and Elif S3 are shields coded as Infantry Defense +30 %: ×1.30 where it was ×1.082, so a Gatot captain on a final panel goes from ×1.00 to ×1.60 Infantry Defense (S1's +30 % and the S2 proxy's +30 % add), and, in ONE synthetic T10 setup (not a corpus battle), a Gatot-led garrison's survivors go from 0.522 at HEAD to 0.712 (0.641 without the S2 proxy row; no captain 0.478). Lloyd S2 Attack +150 % is ×2.5 (was ×1.32); Sonya S2 Lancer Attack +100 %, Rufus S2 and Cara S2 (damage bonuses coded as Attack) likewise. **Whether these proxy rows should stay in the face-value pile was an open owner decision: DECIDED 2026-10-02 (later) — they stay, the face-value column is correct for every hero stat row (see the entry at the top).**
- **Buff / cut asymmetry.** A +25 % Friend buff is now ×1.25; an enemy −25 % cut is still compressed to ×0.917 (at HEAD ×1.069 against ×0.917). Unmeasured: Test E (a buff against a cut, `EXPERIMENT_SKILL_POOLS.md`) decides it.
- **A hero's own penalty is no longer hidden either:** a Seigel captain on a final panel now receives S2's −20 % Infantry Attack (the suppression dropped it at HEAD).
- **NOT affected:** lineups whose only stat rows are enemy cuts or troop-skill rows (bit-identical, tested), and damage-dealt / damage-taken skills (unmeasured, untouched).

**What users will see.** Kits built on stat skills are stronger and captains finally count: the Gen-15 and Gen-16 trios (Hank, Viveca, Estrella, Seigel …) gain their S1/S2 stat rows. Battle length moves: durations on the anchors below. The displayed win% moves wherever a captain has a stat skill; on the 13 golden anchors every move is below.

| Battle | Real (own) | Sim own-win rate before → after | Median turns before → after | Displayed win% |
|---|---|---|---|---|
| T12_01 | win | 1.000 → 1.000 | 9 → 9 | 0.691 → **0.750** flagged |
| T12_02 | win | 1.000 → 1.000 | 11 → 12 | 0.691 → **0.750** flagged |
| T12_03 | win | 1.000 → 1.000 | 16 → 24 | 0.750 → **0.500** flagged |
| T12_04 | win | 0.950 → 1.000 | 26 → 26 | 0.603 → **0.721** flagged |
| T12_05 | loss | 1.000 → 1.000 | 10 → 8 | 0.750, unchanged flagged |
| RAW_01 | loss | 1.000 → 1.000 | 22 → 11 | 0.603 → **0.574** flagged |
| RAW_02 | win | 1.000 → 1.000 | 11 → 8 | 0.750, unchanged flagged |
| RAW_03 | win | 0.000 → 0.000 | 9 → 8 | 0.000 → **0.250** flagged (was the unflagged silent miss) |
| RAW_04 | loss | 0.205 → 0.390 | 28 → 45 | 0.532 → **0.250** flagged |
| RAW_05 | loss | 0.135 → 0.375 | 22 → 35 | 0.511 → **0.279** flagged |
| RAW_06 | win | 1.000 → 1.000 | 10 → 9 | 0.662 → **0.691** flagged |
| RAW_07 | win | 0.000 → 0.000 | 13 → 14 | 0.368, unchanged flagged |
| RAW_08 | win | 1.000 → 1.000 | 11 → 11 | 0.721 → **0.750** flagged |

(n = 200 per anchor, seed 4471; identical at the gate's n = 25 and at n = 20 / 40 / 100 for seed 4471, except RAW_04 and RAW_05, which are sampling outcomes (below). Ten of 13 displayed numbers moved; every one stays flagged; none reads confident-wrong.) **T12_03 is a display regression on a real decisive win:** it displays exactly 0.500 (was 0.750). Its call-stability fell, the sign guard clamps the near-even value to 0.5, and the gate counts it correct only through the `p >= 0.5` tie-break — a tie, not a call. RAW_04 and RAW_05, which the display used to read on the wrong side of 0.5 (0.532 / 0.511), now read 0.250 / 0.279 at n = 200: with the captains' skills counted the strength index and the simulation agree they were losses. Caution on the simulation itself: RAW_04 / RAW_05 sim own-win rates moved from 0.205 / 0.135 to 0.390 / 0.375 — still calls them losses, but close to a coin flip, so the gate's number depends on sampling: RAW_04 reads 0.500 (own call, wrong side) at n = 20 / 25 seed 4471, and RAW_05 reads 0.500 at n = 20 with seeds 3 and 7 (QA 2026-10-02; the hold is exactly 0.50 and the tie-break calls own). **Neither is locked in `golden_baseline.json`.**

**Stage table — every stage measured on the gate before deciding what lands** (baseline = untouched HEAD `a73a517`; per-anchor table n = 200 seed 4471, G12 n = 25).

| Stage | G12 winners (baseline 7) | VERDICT | Regression | pytest: HEAD's original suite against the stage's code |
|---|---|---|---|---|
| Baseline HEAD `a73a517` | 7/13 | PASS | one known FAIL: A1–A4 ranking (A1 9t, A2 11t, A3 15t, **A4: D** 32t, A5 13t) | 345 passed, 2 xfailed |
| A: piles only | 7/13 | PASS, identical table | same one FAIL, identical durations | 338 passed, 17 failures (7 tests + 10 sub-cases): tests that read a stat from the old single accumulator or expect the old product |
| A + B: + captains outside the panel | 9/13 (RAW_04, RAW_05 fixed) | PASS | one FAIL (A3 17t, A4: D 30t, A5 11t) | 332 passed, 23 failures: A's 17 plus the legacy cliff signature, the joiner-suppression test, three disagree-branch tests |
| **A + B + C1: + skill pile at face value (LANDED)** | **8/13** (RAW_05 reads right at the gate's n = 25, a sampling outcome, NOT locked; RAW_04 reads 0.50 flagged) | **PASS** | **ALL GREEN**, A4 now **A** (A1 9t, A2 12t, A3 21t, A4 27t, A5 11t) | 329 passed, 27 failures (16 tests + 11 sub-cases), all encoding superseded expectations or the pre-fix joiner share; **after the companion fix and the updates in this change: see Gates** |
| A + B + C2: + no `mod_gamma` on any stat | 9/13 (RAW_04, RAW_05 fixed) | PASS | ALL GREEN (A1 6t, A2 10t, A3 22t, A4 23t, A5 13t) | same 27; after the companion fix `test_headline_monotone_in_own_troops` still fails (0.805 → 0.735, tolerance 0.05) — not landable without weakening the guard |
| A + C1: no captains | 7/13 | **FAIL: new silent miss RAW_04 (0.547, unflagged)** | two FAILs (A4: D 35t; the guardrail) | not run |

**Why C1 landed and not C2 (the plain account).** C2 (no `mod_gamma` on stats at all) is one winner better at the gate (RAW_04 stays correct) and also turns the regression's A1–A4 line green. It was not landed for two reasons. (a) Its pytest cannot be made green without weakening a guard: `test_headline_monotone_in_own_troops` (the displayed win% must not fall as own troops rise) fails by 0.07 against a 0.05 tolerance — the simulation's hold rate becomes fractional across that scenario and the unchanged knife-edge branch rule dips at one boundary. (b) It also changes arithmetic no experiment has measured — the compression of enemy cuts and troop-skill rows — so lineups with only those rows are no longer identical to HEAD, which this change was required to guarantee. C1 keeps all of those bit-identical. C2 is a one-line change in `_stat_multiplier` (drop the `** mod_gamma` on `rest`); its full numbers are in the table above and the winprob display rule would need a decision first. A+C1 without B fails the gate (a silent miss on RAW_04), so the captains are what makes the face-value pile landable. A (piles only) is landed as part of the stage; on its own it leaves all 13 displayed numbers identical to the baseline (simulation: T12_04 0.950 → 0.945, RAW_02 11 → 12 turns).

**Tests (new `test_stat_skill_piles.py`, 43 tests: 42 passing + 1 strict xfail; mutation-checked: eight deliberate breakages — positive rows back to the product, `mod_gamma` on the whole multiplier, widgets back in the shared accumulator, captains dropped again, cuts into the skill pile, per-copy multiplication or no captains in the display fold, the floor removed — each fail at least one test).** Pile arithmetic through the real code path (two heroes' +25 % → 1.50 not 1.5625; four copies → 2.00, adopted; widget × skill multiply for all 24 orders of the four hero defs and 30 shuffles of the whole list; order independence with troop-skill rows present; a timed row adds into the pile while it is up; Gatot copies add 30/60/120 %). **The law's factor, not a replay:** `TestStatMultiplierMatchesTheLawsHealthFactor` feeds the engine's `_stat_multiplier` two catalog rows that the TEST rescales by hand from level 5 to the recorded levels; the result is the law's effective-Health factor, which fits every H01–H09 clock within one turn with one fitted constant (207.83) and puts H11 → H10 inside (1.0855, 1.1034) at ×1.10 (the two rejected readings sit outside). It checks the law's factor and the pile arithmetic; it does not check that the engine replays the battles. **The replay** (`TestEndToEndReplayOfTheHealthLadder`, strict xfail) runs H01–H11 through `construct.build → skill_defs_from_matchup → simulate_turns` and fails today; its reason names the four missing items listed below. Also: unmeasured kinds keep their arithmetic (6 fixtures × accumulator, delivered multiplier, 3-seed battles, recorded from HEAD); negative rows keep their product; captains apply with a final panel and change the battle; the display fold counts the same pile. Expectations changed in existing tests, each for a stated reason: `test_pvp_turn_engine.py` (ten tests read a stat that now lives in a pile — same numbers for single rows, new accessors `skill_stat` / `special_stat` / `stat_increment`; two are rewritten and renamed: `test_static_hero_stat_skills_stack_multiplicatively` → `…add_in_one_pile`, 1.25×1.15×1.25 → 1 + 0.25 + 0.15 + 0.25, and `…suppresses_own_static_stat_rows_only` → `…applies_captain_stat_rows_and_enemy_cuts`), `test_joiner_mults.py` (Wu Ming test isolates captains), `test_modifier_stacking.py` (legacy cliff signature 0.97 → 1.00, cliff intact), `test_per_attack_effects.py` (three no-change fingerprints re-recorded: all three lineups carry stat-skill heroes; the file's own comment allows this with a note), `test_winprob_disagree.py` (rewritten as rule-level tests, see below), `test_winprob_joiners.py` (the original 0-vs-4 assertions, threshold p < 0.25 unchanged, kept under a strict xfail, see below). `test_duplicate_joiners_stack` is unchanged and still passes (copies stack, now additively).

**What mirroring the lab battles still needs (the engine does NOT yet replay H01–H11).** Through `construct.build → skill_defs_from_matchup → simulate_turns` the eleven battles last 9–96 turns against 117–1035 observed, and the defender wins H04–H09 where the attacker won all eleven (QA 2026-10-02; `test_the_engine_replays_h01_to_h11`, strict xfail). This change delivers the law's stat factor, not the replay. Missing: (a) skill LEVELS — `SideProfile` and `SkillDef` carry none, and the catalog rows are level 5 (+25 % where the lab has +5 % to +20 %); (b) Gatot S2, the clock instrument, is a shield coded as Infantry Defense +30 % with no absorb mechanic; (c) Patrick S2 is missing from the catalog (`GAME_RULES.md` §8: Patrick / Jessie Skill 2 intentionally absent as joiner-irrelevant); (d) the turn engine's single-troop clock is about 9–13× too fast, and the Type-1 router declines these battles (T10 FC2; Eleonora and Patrick are outside its hero set).

**Owner decision pending: the 0-vs-4 joiners headline.** The display's joiner override (Scenario_1, own 0 joiners vs 4: 0.162, directional, unflagged) existed because the simulation was blind to joiners — and it was blind only because `mod_gamma` shrank a +25 % joiner stat skill to +7 %. At face value the simulation sees the deficit itself (own wins 0–5 %), the disagree branch no longer fires, and the unchanged knife-edge rule shows **0.275, flagged coin flip**. Martin's 2026-07-09 rule ("0-vs-4 joiners is an underdog, not a coin flip") therefore fails: `test_no_joiners_vs_four_is_an_underdog_not_a_coinflip` keeps its ORIGINAL assertions (p < 0.25, not flagged) under a strict xfail with the reason "owner decision pending 2026-10-02"; a separate passing test records the engine fact (the simulation now calls the deficit, own-win rate < 0.5). No badge and no winprob rule was changed. Likewise RAW_04 / RAW_05 and Scenario_1 no longer take the decisive-disagree branch, so `test_winprob_disagree.py` now tests that rule directly (controlled strength ratio) instead of through whichever scenario lands on it.

**Known gaps (not fixed here, stated so nobody assumes otherwise).** (1) Only Health is measured; Attack / Defense / Lethality skills are presumed alike. (2) The catalog holds level-5 values: the engine applies +25 % where the lab accounts have +5 % to +20 % (no skill-level concept, pre-existing). (3) Enemy cuts, self-penalties and troop-skill rows are still compressed by `mod_gamma` (an army-scale fit, not a measurement) — see why above. (4) In a RAW profile (widgets not in the panel) the widget row is still compressed by `mod_gamma`, and a widget meeting a buff item given as `own_buffs` multiplies ((1+w)(1+i)) instead of adding — at most w×i (+3 % for 15 % and 20 %); the browser's panel already adds them. Widget + troop-skill rows now multiply instead of adding (≤ +0.9 %, raw profiles only). (5) The legacy path keeps its old suppression (dead path, annotated). (6) `golden_baseline.json::silent_miss_baseline` still lists RAW_03 although it is now flagged (0.250): tightening that ratchet is a decision for the checklist's owner. (7) `docs/GEN16_AUDIT.md` NOTE-1, `docs/GEN16_QA_GATE.md` NOTE-4 and `docs/GEN16_TACTICS.md` item 13 describe the old suppression; they are historical records and were not edited (the Gen-16 tactics study was computed with `panel_is_final=False`, i.e. with captains applied, and used the product form for several skills on one stat). (8) The "joiner share" of the decisive-disagree branch is now computed against troops + captains; the branch rule itself is as shipped. (9) The buff / cut asymmetry and the proxy rows above (Gatot S2, Elif S3, Lloyd S2 …) were open owner decisions: DECIDED 2026-10-02 (later) — the proxy rows stay at face value, and the asymmetry is gone because stat cuts are now one divisor (entry at the top). (10) The engine does not replay the lab battles (previous section).

**Gates.** `py -m wos_sim.backtest` (G12): **8/13 winners (baseline 7), VERDICT PASS**, no locked battle regressed, no new silent miss; the gate also prints an informational line "IMPROVED (update golden_baseline.json locked_pass): ['RAW_05']", which was deliberately NOT acted on: RAW_05 (and RAW_04) are sampling outcomes at the gate's n = 25 (above), so `golden_baseline.json` is NOT re-baselined: `baseline_pass_count` stays 7, `locked_pass` is unchanged (RAW_05 stays in `known_miss`), `silent_miss_baseline` is unchanged (`[RAW_03]`); the only edit to that file against a73a517 is the NOTE text of RAW_03 / RAW_04 / RAW_05 in `known_miss`, which now states the current displayed values and why RAW_04 / RAW_05 are not locked. Composition magnitudes identical (mirror 58.4 %, inf>lancer 49.9 %, inf<marksman 55.5 %, lancer>marksman 72.0 %: those profiles carry no heroes). Displayed p_win per anchor at the gate: T12_01 0.75, T12_02 0.75, T12_03 0.50, T12_04 0.72, T12_05 0.75, RAW_01 0.57, RAW_02 0.75, RAW_03 0.25, RAW_04 0.50, RAW_05 0.28, RAW_06 0.69, RAW_07 0.37, RAW_08 0.75. `py -m wos_sim.regression`: **ALL GREEN**; the pre-existing "turn engine ranks anchors A1–A4" FAIL turns PASS (A4 now an attacker win: A1 9t, A2 12t, A3 21t, A4 27t, A5 11t) and the overfit-guardrail line reads "8/13 winners; locked intact=True; improved ['RAW_05']". `py -m pytest wos_sim`: 345 passed / 2 xfailed before, **388 passed / 4 xfailed / 0 failed after** (+42 passing tests in the new `test_stat_skill_piles.py` and +1 net in the disagree rewrite; xfailed 2 → 4: the strict replay of H01–H11 and the original 0-vs-4 "underdog, not flagged" assertions, strict, owner decision pending).

## 2026-10-01 — Engine: a chance skill worded "all troops' attack …" affects THAT ATTACK only (Mia S1/S2, Flora S1, Reina S2 dodge)

**Engine plus two data rows (owner decision, Martin, 2026-10-01).** The owner's rule: a hero skill worded "all troops' attack has an X% chance of …" (or "grants all troops an X% chance of …") is ATTACK based, not turn based: when it procs, it affects THAT ATTACK only.

**What was wrong.** The engine already rolled these skills correctly, once per attacking class (three classes alive at 50 % = about 1.5 procs a turn, which is what the report counters show). But for four of them it then turned any ONE class's success into a status on the WHOLE side for the whole turn: if only the Infantry rolled, the Lancers and Marksmen were buffed too, and a curse landed on the enemy for every attacker. Measured in the shipped engine with three classes alive: Mia S1 and S2 were live on 83–84 % of turns, Flora S1 on 79 %, and Reina S2 (a 20 % chance to dodge normal attacks, stored as −100 % damage taken on all three classes in both damage channels) made her whole side immune to ALL damage on 46 % of turns.

**What changed.**
- `pvp_turn_engine.py`: `_is_per_attack_effect` picks out the chance skills that are rolled per attacking class, have modifier rows and no multi-turn duration. Their effect now carries the classes that rolled it (`_ActiveEffect.procced_classes`). Friend rows reach only those classes (Reina's dodge protects only the class that rolled it). A Foe Damage-Taken curse (Mia S1 on "the target", Flora S1) is no longer a status on the enemy: each class that rolled it deals the extra damage itself — same size, NORMAL channel only, against the row's receiver(s) (for Mia S1 the enemy front class) — through the attacker-specific damage-versus-target modifier the troop skills already use, composing multiplicatively. Several copies of one skill (joiners) still share ONE status per turn: the classes that rolled are unioned, so a class's attack is affected once, with chance 1−(1−p)^k for k copies (the Flora ladder rule); an entry from an earlier turn is replaced, never merged. The dice, trigger counters, telemetry and proc display are untouched (same seed → same rolls; checked against the raw random stream). Guardrail comment above `_is_per_attack_effect`.
- `loader.py` (two dated normalisations): Mia S2 "Lucky Charm" is stored as Friend Damage Dealt (it was Attack stat rows), field-for-field identical to Molly S2 and Alonso S3 — same wording, and the T12_05 report's `skill_kill_oracle` credits it 23 triggers and 32,814 direct kills, i.e. a direct-damage proc. Reina S2's dodge is category Normal (was Both), so skill damage still lands.

**Who is affected — and who is not.** Affected: Mia S1, Mia S2, Flora S1, Reina S2, and only these (a catalog sweep in the new test pins the set). NOT affected: Greg S2, Alonso S2, Rufus S3 (per-attack, but the text says "for 2 turns": genuine multi-turn statuses, unchanged); Molly S2, Alonso S3, Philly S2, Gregory S2 (direct-damage rows, already per attack); Mia S3 (a single 40 % roll, not "all troops' attack"). Everything else is bit-for-bit as before: old and new engine return identical results on all 216 lineups tried (the 54 other heroes, each as captain and as a duplicated joiner flag, on both sides; 4 runs each at two fight speeds — short battles at the default rate and 43–155-turn battles at rate 8).

| Skill | Wording | Before (whole side, whole turn) | After (that attack only) |
|---|---|---|---|
| Mia S1 | 50 % chance of cursing the target (+50 % damage taken) | live on 84 % of turns, all classes at once, both damage channels | each class's normal attack deals +50 % to the enemy front class on 50 % of its turns; nothing on the enemy |
| Mia S2 | 50 % chance of +50 % damage | Attack stat +50 % on 83 % of turns (≈ +13 % damage after the engine's stat compression) | a direct-damage proc per class per turn, like Molly S2 (an extra skill packet) |
| Flora S1 | 50 % chance of +50 % enemy damage taken | live on 79 % of turns | each class deals +50 % on 50 % of its turns |
| Reina S2 | 20 % chance to dodge normal attacks | whole side immune to ALL damage on 46 % of turns | each class dodges NORMAL attacks on 20 % of its turns; skill damage lands; the front class takes ≈ 80 % of its normal damage |

(Idealised probe, three classes alive for 4,000 turns: before the status was up on 88 % / 88 % / 88 % of turns for Mia S1 / Mia S2 / Flora S1 and Reina's whole-side immunity on 49.6 % — theory 87.5 % / 48.8 %; after, 50 % per class for the curses — all three classes at once on 13.6 % — and 20 % per class for the dodge, all three at once on 0.7 %. Mean multiplier of a class's normal attack: Mia S1 and Flora S1 ×1.44 → ×1.25; damage into Reina's front class ×0.50 → ×0.80.)

**What users will see.** Mia and Flora kits are weaker in expectation — Mia S1 and Flora S1 are worth +25 % per class instead of +44 % — and Mia S2 now adds an extra skill packet on 50 % of each class's turns (≈ +4 % of that class's normal damage at K_skill = 0.15) instead of a side-wide +13 % on 88 %. Reina's dodge is a per-class 20 % chance rather than team-wide invulnerability. Battles with Mia or Flora run up to 5 rounds longer (table below: T12_03 +2, T12_05 +2, RAW_04 +4/+5, RAW_05 +3/+4; T12_04 within ±1, RAW_02 unchanged). Sanity check of the direct-damage reading of Mia S2 (not asserted): on T12_05 the engine's Mia S2 packets now credit ≈ 30,200 kills per battle (mean of 100 runs, 9.7 triggers) against 32,814 kills / 23 triggers in the real report; as a stat buff the slot credited 0.

| Battle (hero) | Real (own) | Sim own-win rate before → after | Median rounds before → after | Displayed win% |
|---|---|---|---|---|
| T12_03 (own Flora) | win | 1.000 → 1.000 | 14 → 16 | 0.750 flagged, unchanged |
| T12_04 (enemy Flora) | win | 0.735 → 0.950 | win 27 → 26, loss 32 → 33 | 0.603 flagged, unchanged |
| T12_05 (own Mia) | loss | 1.000 → 1.000 | 8 → 10 | 0.750 flagged, unchanged |
| RAW_02 (enemy Mia) | win | 1.000 → 1.000 | 11 → 11 (own losses 34.5 → 28.6 %) | 0.750 flagged, unchanged |
| RAW_04 (Flora both sides) | loss | 0.190 → 0.205 | win 25 → 30, loss 23 → 27 | 0.532 flagged, unchanged |
| RAW_05 (Flora both sides) | loss | 0.160 → 0.135 | win 20 → 24, loss 18 → 21 | 0.511 flagged, unchanged |

The other seven golden anchors (T12_01, T12_02, RAW_01, RAW_03, RAW_06–08) contain none of the four skills and are identical; no anchor has Reina. n = 200 per anchor, seed 4471.

**Display layer: no change needed.** `winprob._joiner_mults` folds a chance joiner row as per-proc amount × union uptime 1−(1−p)^k. For Flora S1 flags that is now exactly the engine's expectation (offence ×1.25 for one copy, ×1.375 for two, ×1.469 for four; tested against the engine's measured mean), where the old side-wide status was stronger than the fold. Mia S1's TARGET-receiver row is skipped by the fold (a pre-existing gap: a Mia S1 joiner flag moves the engine by an expected +25 % on the front class but contributes nothing to the displayed win%); not changed here, owner decision pending. No displayed number moved: all 13 golden anchors identical, and the 22-battle calibration set unchanged (calls 16/22, raw Brier 0.1863, LOO 0.2177; `winprob_calibration.json` not regenerated).

**Tests.** New `test_per_attack_effects.py` (23): the catalog sweep (exactly Mia S1, Flora S1, Reina S2; Mia S2 classified as direct damage exactly like Molly S2; Greg S2 / Alonso S2 / Rufus S3 not per-attack effects); Mia S1 and Flora S1 with three classes alive (each class's normal attack carries +50 % on ≈ 50 % of turns, only when THAT class rolled, no Damage-Taken status on the enemy); the Reina dodge (only the class that rolled takes no normal damage, skill channel untouched, front class ≈ 80 %); duplicate copies (per-class chance 1−0.5² = 75 %, never applied twice; same-turn union, no leak from an earlier turn); dice and proc display unchanged against the raw random stream; a no-change proof (numbers captured from the pre-change engine on lineups with Greg, Alonso, Rufus, Molly, Philly, Gregory and joiner flags, hard-coded); the display-fold agreement. Mutation-checked: re-introducing the side-wide status, dropping the union, leaking classes across turns, or keeping the enemy status each fails the new tests. `test_refresh_window_sweep.py` and `scripts/refresh_window_sweep.py` updated: per-attack effects have no window, so the sweep prints them as SKIP lines (it had audited Flora S1 and Reina S2 as side-wide windows); full-catalog sweep now 123 timed rows OK (was 133: Mia S1/S2, Flora S1, Reina S2 account for the 10), 0 dark, 0 applied outside a window.

**Known simplifications.** (1) Lancer Ambusher and Marksman Volley extra attacks are normal-channel packets in the engine, so they also carry their class's Mia/Flora proc for that turn (the engine does not roll per extra attack). (2) `docs/GEN16_TACTICS.md` and other earlier analyses of Mia/Flora/Reina lineups were computed with the old side-wide behaviour.

**Docs.** `GAME_RULES.md` §3 (the per-attack rule) and §4 / §6c item 3 (Ambusher clarified, owner 2026-10-01: an EXTRA attack on the Marksmen, the Lancers also make their normal attack — the engine already did this, no engine change); `docs/PROC_CATALOG.md` (Ambusher row, per-attack scope note, Mia / Flora / Reina rows); `docs/HERO_KITS.md` (Flora scope note, new Mia and Reina entries).

**Gates.** `py -m pytest wos_sim` 322 passed / 2 xfailed before, 345 passed / 2 xfailed after (+23 new tests). G12 winner lock 7/13 (baseline 7), VERDICT PASS, same winners, `golden_baseline.json::silent_miss_baseline` unchanged (`[RAW_03]`). Regression: only the pre-existing "turn engine ranks anchors A1–A4" line (anchor durations A3 11 → 15, A4 27 → 32, A5 9 → 13 turns, A1/A2 unchanged; winners unchanged).

## 2026-10-01 (later) — Displayed win%: a decisive disagreement between the strength index and the simulation is no longer a confident call

**Display layer only (`winprob.hybrid_win_prob_ex`, decisive-disagree branch); the engine is unchanged.** This is option (b) from `ENGINE_HANDOFF_refresh_window.md`, the follow-up Martin asked for when the 2026-09-28 refresh-window fix turned RAW_05 into a 0.991 unflagged miss.

**What was wrong.** When the joiner-folded strength index and the turn engine disagree decisively, the display blended from the near-even value toward the strength sigmoid with weight max(edge distance, joiner share). Two defects: (1) the near-even value's sign guard pins it at exactly 0.5 whenever the kernel sweep (which uses the same multipliers as the index) sides with the index against the engine, so ANY weight crossed to the index's side; (2) the edge-distance term let a TROOP-driven disagreement drift all the way to the sigmoid, trusting a static index over the simulation that had actually seen the troops. The only two real decisive disagreements on record are RAW_04 (engine 0.20, index says own wins, real loss) and RAW_05 (engine 0.25, index 1.33×, real loss): the engine was right in both, the display read 0.976 and 0.991.

**What changed.** The blend weight is the joiner share alone (the part of the gap the engine is blind to; still measured on the 0-vs-4 fixture, where the engine calls own the winner at 1.00). A troop-driven disagreement stays at the near-even value. The branch's coin-flip badge now follows the number: a value inside the near-even display range (0.5 ± DAMP/2 = 0.25–0.75, the only values the near-even branch can produce) is flagged; a value beyond it (the 0-vs-4 override) stays directional. Monotone in own strength (flat until the engine's own flip lifts it, so the previously tolerated 0.05 dip at that boundary is gone), continuous at the band edge, no new constant. The two agreeing branches are untouched; RAW_03 stays 0.000.

| Battle | Real (own) | Before | After |
|---|---|---|---|
| RAW_04 | loss | 0.546 unflagged (0.976 before the fold) | 0.532 flagged coin flip |
| RAW_05 | loss | 0.742 unflagged (0.991 before the fold) | 0.511 flagged coin flip |
| Scenario_1, 0 vs 4 joiners | — | 0.162 directional | 0.162 directional (unchanged) |

**Also designed (no code):** `wos_sim/formula_research/EXPERIMENT_GATOT_SHIELD.md`, the pre-registered Gatot shield ladder (item 3): vary the number of T6 Infantry killers against minimart's Gatot-led T1 Infantry to decide whether the shield is a subtractive per-turn budget or a multiplier and whether dealers pool linearly or as √N; frozen prediction table and decision rule; the engine's +30 % Defense proxy for Gatot S2 is unchanged until the ladder is fought.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed before the new test file; `test_winprob_disagree.py` adds 4 (RAW_04/RAW_05 hedged and flagged; the 0-vs-4 override kept; badge rule exact on every disagree anchor). G12 winner lock 7/13 (baseline 7), VERDICT PASS; `golden_baseline.json::silent_miss_baseline` shrinks to `[RAW_03]` (RAW_04 and RAW_05 are flagged now, and the ratchet forbids un-flagging them). Regression only the pre-existing A1–A4 line. 22-battle calibration: calls 16/22 unchanged, raw Brier 0.2002 → 0.1863, LOO 0.2177 unchanged, the only move above 0.05 is RAW_05.

## 2026-10-01 — Displayed win%: duplicate timed/chance joiner copies count once; Damage-Dealt joiners now move the number

**Display layer only (`wos_sim/predictor/winprob.py`); the engine is unchanged.** Two fixes to the joiner fold behind the displayed win% (the effective-strength index that feeds the near-even / decisive branches and the call-stability sweep):

- **Duplicate copies of one joiner skill are folded by the measured rule.** Copies are grouped by (side, hero, skill slot). Passive stat rows stack per copy, (1+x)^k − 1 (Wu Ming 2026-09-11, Norah 2026-09-29). Timed and chance rows put ONE status on the troops however many copies fire (Ahmose 2026-09-29: 1/2/3 copies = 673 turns; Flora 2026-09-30), so they fold as per-proc amount × duty cycle × union uptime 1 − (1−p)^k. Before, every copy multiplied separately (two Renee copies read as ×4 Lancer damage; now ×2).
- **Damage Dealt rows fold into offence** the way Damage Taken folds into toughness (+25% dealt ≈ ×1.25 offence). Before, the fold ignored every Damage-Dealt joiner Skill 1 (Jessie, Reina, Aisling, half of Nora; Gen-16 QA gate Round 3 note / Round 5 R5-MINOR-1), so those joiners never moved the displayed number. Timed rows are credited at the loader's expected value (Renee S1: +200% for 1 turn every 2 turns = +100%).

**What moved (22-battle calibration, `calibrate_winprob.py`, run to scratch):** calls unchanged 16/22; raw displayed-win% Brier 0.2179 → 0.2002 (better); calibrated leave-one-out 0.2177 unchanged. `winprob_calibration.json` was NOT regenerated: its `brier_old_heuristic` is the 2026-07-28 snapshot and a fresh fit would leave the calibrated LOO worse than the raw heuristic. Seven displayed numbers changed:

| Battle | Real outcome (own) | Before | After | Branch after |
|---|---|---|---|---|
| T12_01 | win | 0.750 | 0.691 | near-even (flagged) |
| RAW_02 | win | 0.691 | 0.750 | near-even (flagged) |
| RAW_03 | win (defender) | 0.368 flagged | **0.000** | decisive-agree |
| RAW_04 | loss | 0.976 | 0.546 | decisive-disagree |
| RAW_05 | loss | 0.991 | 0.742 | decisive-disagree |
| RAW_07 | win | 0.500 | 0.368 | near-even (flagged) |
| RAW_08 | win | 0.632 | 0.721 | decisive-agree |

**RAW_03, stated plainly.** The attacker brought three Jessie copies (Damage Dealt +25% each → ×1.95 offence). With those credited, the strength index puts the attacker decisively ahead, and the simulation is unanimous that the defender loses (call-stability 0.0), so the display no longer hedges: 0.000 for a battle the defender really won. The old 0.368 was an accident of ignoring Jessie, not a judgement. This is the known garrison structural gap (large defenders under-credited); RAW_03 was already listed in `golden_baseline.json::silent_miss_baseline` (note updated). RAW_04 and RAW_05 (real losses the simulation calls correctly) are much less confidently wrong but still on the wrong side; the decisive-disagree rework below addresses them.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, no new silent miss; regression only the pre-existing A1–A4 line.

## 2026-09-30 (evening) — every-N-turn skills fire first at turn N

**Engine.** A hero skill described as "every N turns" now fires first at the END of its first cycle (turn N) and then every N turns. Before, 15 such skills fired on turn 1 (Vulcanus S3, Bradley S3, Hank S3, Flora S3, Hendrik S2/S3, Aisling S2/S3, Ursar S2, Gordon S2/S3, Lloyd S2, Jeronimo S3, Sonya S3, Wayne S1, Renee S1); only Ahmose S1 (turn 5) and Cara S3 (turn 2) had explicit starts. Evidence: Vulcanus S3 fires on turns 3, 6, 9 (the Type-1 law's clock, `troop-passives.md`), and Ahmose S1 on 5, 10 (673 turns → 134 fires; a turn-1 start would give 135). Uptime is unchanged; the first window moves later and trigger counts drop by one per battle. Implemented in `_make_hero_skill` (`start_turn = max(explicit, N)` for turn-cadence skills); per-strike, per-attack and chance skills are untouched. Tests: cadence table (Vulcanus S3 → 3, 6, 9 …), Ursar S2 window tests (nothing on turn 1; Lethality 2–3 and 4–5, Defense on 2 and 4), the no-Marksmen captain-trigger test moved to turn 3.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, every displayed p_win identical; composition anchors identical; regression only the pre-existing A1–A4 line (A1 8 → 9 turns); 22-battle calibration unchanged (calls 16/22, Brier 0.2179 / LOO 0.2177, no p_win move > 0.05).

## 2026-09-30 — Ahmose Viper Formation: 5-turn cycle, duplicate copies share one status; Norah ladder; A05 record corrected

Source: Martin's 2026-09-29 Gatot-clock ladders (`wos_sim/data/experiments/Norah_Ahmose_2026-09-29`, 10 Type-1 reports ingested by Codex, registered in the corpus).

### Engine: Ahmose S1 (owner-approved 2026-09-30)

- **Cadence every 5 turns, first fire on turn 5** (was every 4 from turn 4). "Pauses the attack once every four times" = four attacks then a pause, and the skill fires on the pause: 673 turns → 134 triggers, 705 → 141. `loader._normalize_skill_effect` sets the row's frequency to 5 (the workbook says 4); `_hero_skill_start_turn` returns 5. Uptime of the 2-turn shield drops from 50 % to the measured 40 %.
- **Duplicate copies of a timed skill share ONE status.** 1, 2 and 3 Ahmose copies all gave 673 turns; a Lv2 captain plus two Lv1 joiners gave the same 705 as the Lv2 captain alone; the report's aggregate counter scaled with the copies (134 → 268 → 402, i.e. 134 per copy). `_add_active_effect` now merges active windows by `_status_key` = (side, hero, slot) for captain/joiner hero skills instead of the per-copy source id, so the second and third copies refresh the same status instead of multiplying with it. Per-copy trigger telemetry is unchanged. Scope: the rule reaches every hero whose Skill 1 is timed or chance-based — measured on Ahmose; Gordon and Logan (timed) follow the same logic, and Alonso, Flora, Greg, Hector, Lynn, Mia, Molly and Natalia (chance-based) are covered by extension, unmeasured (a Flora ×2 ladder would settle them). Passive rows are untouched and still stack (Norah, Wu Ming, Reina S1). Troop, T12 and Lynn S3 (self-stacking whitelist) unchanged. Simulation-level side effect on the golden anchors: RAW_04 and RAW_05 own win rates move 0.425 → 0.125 and 0.225 → 0.175, toward the real results; no displayed number moved. Follow-up: the win-% display (`winprob._joiner_mults`) still folds every duplicate joiner copy, so display and engine now disagree for duplicate timed/chance joiners (QA Round 5 R5-MINOR-1) — owner decision pending.
- Measured skill factors after the stage-6 Defense×Health correction: Lv1 1.036 (2-of-5 cycle model 1.042), Lv2 1.086 (model 1.111) — the reduction lands at roughly 88 % / 79 % of face value; the engine still applies the level-5 value (no skill-level concept; known gap).
- Tests: `TestAhmoseLadder20260929` (fires on 5/10/15…, 134 in 673 and 141 in 705; three copies = one status; three copies = three trigger counters), `test_ahmose_skill_1_pauses_infantry_and_delays_defense_window` and the cadence table updated to the 5-turn cycle.

**Gates.** `py -m pytest wos_sim` 318 passed / 2 xfailed; G12 winner lock 7/13 (baseline 7), VERDICT PASS, every displayed p_win identical to the previous run; composition anchors identical; regression only the pre-existing A1–A4 line.

### Norah ladder (no code change)

281 / 289 / 297 / 306 turns for 0 / 1 / 2 / 3 Lv1 copies, panels identical. Copies STACK (no-stack would read 289 for all three); each copy delivers ≈2.75 % against a nominal 3 %. Additive vs multiplicative is not separable at this level (predictions within one turn); the engine's multiplicative rule (Wu Ming ladder, 2026-09-11) stands.

### Data: A05 record corrected

A05's defender Stat Bonuses panel had been ingested with the A04 control's values (Infantry 189.1/181.7). Martin re-checked the source screenshot: the A05 panel is identical to A06's (306.7/299.4/112/108.7), as expected for the same captain with only joiners changed. Corrected in-file and registered in `_corpus/corrections.json`; corpus rebuilt. With the right panel A05's skill factor is exactly A06's.

### Flora ladder, killer side (G01–G04, 2026-09-30 evening) — chance-based copies confirmed one-status

Garrison of 30 T6 Infantry with Gatot + 0/1/2/3 Flora Lv1 flags versus minimart's single T1 Infantry with Gatot (the victim): 52 / 44 / 41 / 39 turns, Flora procs 0 / 22 / 46 / 59. Each copy rolls independently at ≈0.50 per turn and the report counter is the sum over copies. The extra damage per turn grows with the number of turns that have at least one proc, not with the number of procs: relative to one copy it is 1.48× (two copies) and 1.83× (three), where one shared status predicts 1.6× / 1.8×, additive stacking 2.2× / 3.0× and multiplicative 2.3× / 3.2×. Fitting the victim's Gatot shield from rung 1 (it absorbs ≈72 % of each turn's gross damage, which is why a 10 % proc moves the clock by 18 %), the one-status rule predicts 40.2 and 39.4 turns for rungs 2 and 3 against 41 and 39 observed; the stacking rules predict 33–37. This measures what the 2026-09-30 engine change had only extended by analogy: duplicate chance-based copies share one status. No further code change; `GAME_RULES.md` §3 upgraded from "by extension" to measured. Earlier that day the F01–F04 ladder had Flora on the garrison while the attacker took zero losses, so its unchanged turn counts were by construction and carried no stacking information (documented in `docs/HERO_KITS.md`).

### Also learned

Ahmose's hero card as captain added +117.6 Attack / +117.7 Defense and nothing to Lethality/Health — consistent with the GEN_STAT Lethality/Health column being the exclusive gear's stat (absent without the gear). Tactics report consequences: Ahmose ×N is worth Ahmose ×1; Flora ×2 is suspect for the same reason (timed buff), untested.

## 2026-09-28 — Gen-16 heroes + engine refresh-window fix

### Engine: skills that repeat now repeat (refresh-window fix)

**Bug.** A skill described as "every N turns, X for N turns" re-fires exactly as its previous effect window ends. `wos_sim/pvp_turn_engine.py::_add_active_effect` merged the two windows but kept the FIRST firing's start turn; each row's expiry was then counted from that original start, so from the second window on **nothing was applied while the skill kept logging triggers and the UI kept showing the proc**. Skills fully dark after their first window: Ursar S2, Vulcanus S3, Rufus S2, Dominic S2, Elif S3, Ahmose S3, Logan S1. Partly dark: Rufus S3, Greg S1/S2, Alonso S1/S2, Flora S1, Gisela S2/S3, Hector S1, Lloyd S3, Lynn S1, Magnus S2, Mia S1/S2/S3, Molly S1, Natalia S1, Philly S3, Reina S2 — 70 timed rows across 26 skills in the standard sweep (T6 troops). With T10+ troops, whose Volley extra attacks add per-strike re-fires, Ligeia S2, Ligeia S3 and Xura S2 were also partly dark: 73 rows across 29 skills. Found by the Gen-16 QA gate (`docs/GEN16_QA_GATE.md` MAJOR-1).

**Fix (owner decision, Martin, 2026-09-28: "the pattern should always repeat itself rather than stop").** The merged window is re-anchored on the newest firing (`max(existing.starts_at, effect.starts_at)`), so every row's duration restarts on each re-fire. Verified with the catalog-wide probe `py scripts/refresh_window_sweep.py "E:/WOS/Battle Simulator"`: 133 timed rows across all 57 heroes applied exactly on the union of their windows, 0 dark, 0 applied outside a window. Real-data support: the Lab Rat Ursar report (139 S2 triggers vs 138 predicted by the every-2-turns cadence) and the stage-6 law's continuous Vulcanus S3 fold.

**What users will see.** Skills with these patterns are stronger than before, as their descriptions say. An Ursar-led rally's losses read about 3.6 points lower and battles 1.5–2.2 rounds shorter than before; Vulcanus S3's −60 % Defense shred now applies every turn instead of 3 of 218. Six of the 13 golden anchors resolve 25–30 % faster; the others change between −22 % and +3 %. The A1–A4 duration error grows from ≈7.1 to ≈10.4 turns, and some magnitudes drift (T12_04 simulation hold 0.95 → 0.65; RAW_02 own losses 22 → 35 %). `rate=168` was calibrated while these skills were dark; nothing was re-tuned, per the no-fudge rule.

**Gates.** G12 winner lock 7/13 (baseline 7, no locked battle regressed); composition-magnitude anchors byte-identical; regression only the pre-existing "turn engine ranks anchors A1-A4" line. Simulation-level winners improve to 9/13 (RAW_04 and RAW_05 now called correctly by the sim).

**Accepted consequence — RAW_05 display miss (recorded, not hidden).** The win-% display (`winprob.py` `decisive_disagree` branch) overrides a simulation it disagrees with when the paper-strength estimate is decisive. With the sim now correctly calling RAW_05 a loss, that override turns the displayed number from 0.675 (flagged coin-flip) into 0.991 (unflagged). RAW_05 is therefore added to `golden_baseline.json::silent_miss_baseline` with a note naming the display branch as the cause. Displayed-win% Brier on the 22-battle set moves from 0.1817 to ≈0.218 (measured post-fix). The branch's note text also misattributes the number ("win% = the simulation's own margin" while it is the strength-estimate override; `winprob_calibrated.py`). **Follow-up recommended:** rework the display branch so a stable simulation disagreement can never produce a confident unflagged call (option (b) in `ENGINE_HANDOFF_refresh_window.md`), fix that note, then remove the RAW_05 baseline entry. **Owner acceptance of the RAW_05 baseline entry is to be confirmed explicitly** (the engine-change checklist has no owner-exception clause). QA review of the fix: `docs/GEN16_QA_GATE.md` Round 4 — APPROVED WITH NOTES.

**Tests.** `test_same_skill_duration_reproc_refreshes_instead_of_stacking` now asserts the turn after a re-proc is live; `TestGen16EngineSemantics::test_ursar_skill2_turns_3_and_4_stay_live_after_refresh` (formerly an expectedFailure tripwire); `test_modifier_stacking.py` uses `_cliff_scenario()` (rally Lancer lead Dominic → Estrella) because Dominic S2's per-strike +25 % target damage taken is now live every turn and lifted the legacy fixture off its −100 % immunity floor.

### Gate tooling: the silent-miss detector was blind

`wos_sim/eval_reports.py` flagged a wrong call as "honest" whenever the engine note contained "near-even"; since `41a17ea` the directional note ends "… this battle is not near-even", so every miss counted as flagged and G12 could never fail on a silent miss. Fixed to read `Forecast.near_even` / `Forecast.confidence == "coin_flip"`; guarded by `test_golden_anchors.py::TestSilentMissDetector`. Commit separately from the engine fix.

### Heroes: Generation 16 — Seigel (Infantry), Ursar (Lancer), Aisling (Marksman)

Added end to end without workbook edits, following the Gen-15 pattern: `wos_sim/data/hero_generations.json`, `wos_sim/hero_stats.py` `GEN_STAT[16] = (21.317, 5.325)` (wiki Expedition Attack/Defense 2131.70 % and exclusive-gear Expedition Lethality/Health 532.50 %, the mapping Gen-15's panel confirmed; PROVISIONAL until a Gen-16 stat panel is captured), `wos_sim/loader.py` `_SUPPLEMENTAL_HEROES` + 35 `_SUPPLEMENTAL_SKILL_ROWS` (wiki-verbatim comments; Ursar S2 cadence every 2 turns corroborated by the Lab Rat report), portraits + skill icons + manifest + image blocklist, `prototype/index.html` `ROSTER` / `HERO_GEN_STAT` (generation picker offers Gen 16), display cache and `widget_effects.js` (new generator `scripts/build_widget_effects.py`), data scripts version-tagged `?v=20260928`. Wiki typo "Rock Strom" shown as "Rock Storm". Repeatable recipe: `TOOLS.md` § "Add a new hero generation". QA gate PASSED (`docs/GEN16_QA_GATE.md`), audit SEAMLESS WITH NOTES (`docs/GEN16_AUDIT.md`), tactics `docs/GEN16_TACTICS.md`.

### Rules doc

`GAME_RULES.md` §3: duplicate joiners stack, but same-skill Damage-Taken reductions compose multiplicatively (measured 2026-09-11, Wu Ming ladder); Damage-Dealt increases multiplicative by symmetry only (unmeasured). The earlier "additively" wording pre-dated the measurement.
