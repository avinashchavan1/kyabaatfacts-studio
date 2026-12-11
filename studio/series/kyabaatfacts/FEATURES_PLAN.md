# New features (owner, 10 Dec 2026) — resumable checklist

Context: "complete the reels in production" = the generated-but-unpublished reels (R016, R018, R019, R020, R021, R022, R023, R024).
R021 + R024 are done (Vox, 0 still stretches). R016, R018, R019, R020, R022, R023 get a real-visuals + motion upgrade
(stay kbAuto: their topics are not Vox topics), then render one at a time; approved ones go back to review (owner's rule).
Published reels are frozen (PLAYBOOK 45) — never touched.

## 1. Auto Vox per topic
- [x] `scripts/vox_draft.py <ID>`: for a reel whose category is a Vox topic (HIS, MON, WRD, INV, FIRST), writes a first-draft
      `src/shots.js` on the Vox kit from script.json + timeline words: theme, claim-first hook (from shot 1), one station per shot
      (headline from the English line, key numbers as glyph/strip cards cued on their spoken words, proof photos as taped prints,
      Bean at the reveal, `VOX.endCard`, `coverCard`), `capAnchors` auto-aligned (number/name matches), `focus` per shot.
- [x] `prep_reel.py`: Vox-topic reels get the draft automatically; others keep kbAuto.
- [ ] PLAYBOOK + skill note; template sync.

## 2. Photo finder in the app
- [x] Backend: `scripts/photo_suggest.py <ID>` searches Commons/NASA per shot (query from the shot's English line + claims),
      filters licences, stores candidates in a new `photo_candidates` table (migration), with thumb URL, licence, author, source.
- [x] App: "Photos" tab on the reel page: candidates per shot with licence/credit; owner taps Approve / Skip.
- [x] Approved candidates are installed by `scripts/photo_apply.py <ID>` (photo_add for kbAuto, print slot for Vox) on the next session.
- [ ] Template sync; app deploy (Netlify credits — see below).

## 3. Performance → ideas
- [x] `scripts/perf_ideas.py`: joins stats_daily (views, watch time, saves, shares per post) with each reel's category, style
      (vox/kbAuto), hook type, length, posting slot; ranks what works; writes `PERF.md` + a `perf_insights` row.
- [x] Idea bank scoring uses it: ideas in strong categories/styles get a boost (ideas.score_parts.perf).
- [x] App: Ideas page shows "Why this next" from the insights; Stats page gets a "What works" card.
- [ ] Template sync; deploy.

Note (11 Dec 2026): the app moved to Vercel (kyabaatfacts.vercel.app, `bash scripts/deploy.sh`). Earlier: Netlify ran out of build credits on 7 Dec — check before deploying.

Deploy status (10 Dec 2026): app builds; Netlify refuses new deploys (account credits exhausted). Template has both features (PR #93).
