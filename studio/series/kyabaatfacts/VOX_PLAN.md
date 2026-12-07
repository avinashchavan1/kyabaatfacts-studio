# Vox v3 upgrade — resumable checklist (owner, 7 Dec 2026: "do all, no compromises, resumable")
Owner's answers: mascot = living googly eyes (show once in R024, then lock); Vox for explainers (history, money, words, inventions, firsts),
real-photo/clip style for nature, animals, space, places; paper sounds: real recordings if reachable, else synth; quality first, then speed (~20–25 min/render).
Each step is committed on its own. To resume: find the first unchecked box, read its notes, carry on. R024 voice/score are never re-recorded.

- [x] 1. Kit: R024 compositor → shared `studio/engine/art/vox.js` (everything under `VOX.*`, palette overridable); R024 shots.js = config + stations only; stills match.
- [x] 2. Speed: cached paper sprites + baked shadows, pre-blurred far/near layers; target ≤ 25 min render.
- [x] 3. Word-exact timing: narration API with timestamps → per-take alignment → timeline `words`; kit `VOX.word(id, text)`; captions use it (new recordings only).
- [ ] 4. Hook in motion (₹ tears out of paper on frame 1) + seamless loop (last frame = first frame).
- [ ] 5. Music hits: `hit` / `riser` / `sting` in foley.py on stamp, reveal, station changes.
- [ ] 6. Paper craft: real paper textures (CC0), fibrous torn edges with white core, creases/folds.
- [ ] 7. Photo cut-outs: torn-edge + newsprint option, lifted subject (2.5D) from a polygon.
- [ ] 8. Devices: chart that draws itself, before/after split, map + pins (India outline only if it follows the official boundary; else skip and say so).
- [ ] 9. Mascot: googly-eyes paper buddy (peek, point, hold, react, blink) in R024 → owner sign-off → lock in series.json.
- [ ] 10. Real paper sounds from Commons audio (CC0/CC BY) into foley.py; synth fallback.
- [ ] 11. R024 v3: render, check, upload; CLAUDE.md rules; template sync (vox.js, foley, narration, thumbnail).
