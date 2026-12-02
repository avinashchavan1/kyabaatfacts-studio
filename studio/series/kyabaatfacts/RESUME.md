# Resume point: reel prep (scripts + art + photos for unrecorded reels)

Last checkpoint: 2 Dec 2026. Status of every reel is in `PREP.md`; this file says how to carry on.

## Where things stand
- Prepared (script.json, shots.js, draft timeline, research notes): see `PREP.md` (`**prepared**` rows), up to **R146** (all scripts R016–R146 done; QA pass on all reels done 2 Dec; photos done except R142 fort — Commons 429s; retry "File:1857 jhansi fort2.jpg" or "File:Ramparts of Jhansi Fort.jpg").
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
