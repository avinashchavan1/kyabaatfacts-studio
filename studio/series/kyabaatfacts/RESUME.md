# Resume point: reel prep (scripts + art + photos for unrecorded reels)

Last checkpoint: 2 Dec 2026. Status of every reel is in `PREP.md`; this file says how to carry on.

## Where things stand
- Prepared (script.json, shots.js, draft timeline, research notes): see `PREP.md` (`**prepared**` rows), up to **R146** (all scripts R016–R146 done; QA pass on all reels done 2 Dec; all photos done, R142 fort gate added 3 Dec).
- **Next:** fill the open photo slots (rows with `photos TODO` in PREP.md), then record once ElevenLabs credits are topped up.
- **Photos still open:** rows in `PREP.md` that say `photos TODO`.
- **Recording blocked:** ElevenLabs credits are low (~684 chars). The owner will add a new key; then record with
  2 takes per line (`make_reel.py narration` / `pick` / `audio`) and a score per reel (`engine/py/gen_score.py R 2`).
- **Voice decision (owner, 2 Dec 2026):** stay on ElevenLabs (Bunty). The local VoxCPM2 test was rejected (`CHANNEL.md`).

## How one reel is prepared (repeat per reel)
1. Research by web search; read the results; drop or honestly frame anything not confirmed.
2. Write `prep_src/rNNN.py` (copy a recent one, e.g. `prep_src/r107.py`; it calls `scripts/prep_reel.py:reel(...)`), then run it:
   `python3 studio/series/kyabaatfacts/prep_src/rNNN.py`
3. `cd studio && python3 make_reel.py draft-timeline series/kyabaatfacts/reels/RNNN`
4. Contact sheet: `CHECK_OUT=/tmp python3 series/kyabaatfacts/prep_src/check.py RNNN`, then look at `/tmp/RNNN_check.jpg`
   (fix overlaps, emojis that mislead such as 🍥 🗽 📅 💰 🫐 🍮; counters round to integers, so use `big` for decimals; on dark bgs give `big`/`counter` `col: KB.Y` or `KB.RED`, the default is ink; `list` shows 3 items max; `compare` is a numeric bar chart `{ a: [label, n], b: [label, n], unit }`; give a label `until` when a stamp follows in the same sentence).
5. Update the reel's row in `PREP.md` (and the title in `PLAN.md` if it changed), then commit and push.

## Photos
- Careful: re-running a `prep_src/rNNN.py` rewrites shots.js and script.json and drops photos added later with photo_add.py; re-add them (or edit shots.js by hand) after a re-run.
- Find: `python3 scripts/photo_find.py search "<query>" 8` (Commons; retry on 429) or `nasa`/`nasaget`.
- Add: `python3 scripts/photo_add.py <ID> <key> "File:<name>" <shot> "<what it shows>"`.
- Look at every photo: no people you could recognise, no logos, no text or watermarks; crop if needed (PIL).

## L01 pilot (16:9) — status 3 Dec
- Research (`longform/L01/research/beat*.md`), script (`prep_l01.py` → `src/script.json`, 31 shots, 4 acts, 51 claims, 10 media), wide art (`src/shots.js`; the wide mapping lives in `art/brand.js`: `KB_WIDE`, `KB_WM`, `kbWideUI`) are done; stills checked.
- Next: record narration (2 takes, ~12k chars) + act scores (`gen_score_acts.py`) once ElevenLabs credits reset (24 Dec) → `make_reel.py pick/audio/render` on `series/kyabaatfacts/longform/L01`.
- Then derived tall reels from the same VIS: R130 (Mattur), R115 (Loktak), R091 (Lonar), R056 (root bridges), R017 (Chand Baori).

## Batch R147–R196 (turns 15–17, started 4 Dec)
- Titles in PLAN.md (all 20 categories in fair rotation; notes mark claims to frame honestly). PREP.md rows say "to prepare" until done.
- Prepared in 5 parallel lanes of 10 (R147–156, 157–166, 167–176, 177–186, 187–196); each reel commits on its own, so any reel still "to prepare" just needs the usual steps (research/RNNN.md → prep_src/rNNN.py → shots.js → photos → check).
- Voice: ElevenLabs 39,316/40,000 used; resets 24 Dec. Recording order after reset: L01 (≈11.9k chars, 2 takes) then the oldest prepared reels.
- Before recording: re-read the RBI pages for R168 (RBI site blocked here; claims rest on Wikipedia). Optional 2nd photos when Commons allows: R167, R172, R173.
- Photos TODO (Wikimedia was throttled; candidates in each research note; put the proof slot back in the VIS, then photo_add.py): R190 (Galaxea polyps, NOAA reef), R192 ("A top view of Shillong.jpg"), R194 ("Authentic tandoori chicken.JPG", "Butter Chicken in tomato gravy.jpg"), R196 ("Black hole - Messier 87 crop max res.jpg"). Optional: R189 village-house photo instead of the Sylhet resort.
- More photos TODO (Commons 429s; files named in each research note): R152 (Scinde Dawk stamps, check the embossed lettering is OK on screen), R153 (mosquito), R154 (two rasgulla photos), R184 (Kamalabari Satra). Near-minimum length, check after recording: R148, R150, R151, R156.
- Batch R147–R196 fully prepared (7 Dec). More photos TODO: R162 ("Dr Jenner's House - geograph.org.uk - 5827301.jpg", shot 4), R166 ("Razia Jital.JPG", shot 5), R157 (a logo-free zebra crossing). Check lengths after recording: R166 (~91 s draft), R157/R162/R164/R165 (~81 s).
