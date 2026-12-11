# Handoff for the next session (written 11 Dec 2026)

## Rules that changed this session (all in CLAUDE.md / PLAYBOOK)
- **Vox for everything** (owner, 10 Dec): every new/unpublished reel uses the Vox cut-paper kit (`studio/engine/art/vox.js`, PLAYBOOK 44),
  category desk colours in `series/art/brand.js → VOX_THEMES`. Start from `python3 scripts/vox_draft.py <ID>`, then refine by hand.
- **Published reels are frozen** (owner, 10 Dec; PLAYBOOK 45): `make_reel.py render`, `media.py`, `masters.py`, `vox_draft.py` refuse a reel whose
  app stage is `published` (override `ALLOW_PUBLISHED=1` only on the owner's explicit request). Always check the APP stage
  (`python3 -c "import sys;sys.path.insert(0,'scripts');from channel import published_stage;print(published_stage('R0xx'))"`), not stages.json.
- **Mascot Bean** is locked (`series.json → mascot`). Profile picture + YouTube banner use Bean (brand/kit/bean).
- Back-to-review fix (11 Dec): `media.py` sends an approved reel back to review whenever a new preview/cover is uploaded.

## Where the reels stand
- Published (frozen): R001–R016. Do not touch.
- Unpublished, all in Vox and uploaded for review: R018, R019, R020, R021 (approved by owner), R022, R023, R024.
- R017 waits on the long video L01. R025 onward (172 reels): scripted, NOT voiced, each has a Vox first draft (`shots.js`;
  old kbAuto kept as `shots_kbauto_old.js`). Next production step per reel: voice (ElevenLabs, 2 takes) → refine the Vox draft to R024 quality
  (word cues `VOX.word`, capAnchors, Bean, real photos/clips) → stills → render → check (`scripts/pace_check.py`) → upload.

## New features
- Auto Vox per topic: `scripts/vox_draft.py`, run automatically by `prep_reel.py`.
- Photo finder: `scripts/photo_suggest.py <ID>` → owner approves in the app (reel → Photos) → `scripts/photo_apply.py <ID>`.
- Performance → ideas: `scripts/perf_ideas.py` (writes PERF.md + perf_insights; idea scoring). Run it by hand for now (could be added to a timer).
- **App is on Vercel (11 Dec 2026)**: https://kyabaatfacts.vercel.app (project `kyabaatfacts`). Deploy with `bash scripts/deploy.sh`
  (token: network secret for api.vercel.com). Supabase login redirect list has the Vercel address added (shared project: ADD only,
  never remove other apps' entries); function secret APP_URL = Vercel, APP_URL_ALT = the old Netlify address (still signs in).
- **Custom domain (11 Dec 2026)**: https://kyabaatfacts.avinashchavan.com is the app address (Squarespace CNAME `kyabaatfacts` →
  kyabaatfacts.vercel.app, attached to the Vercel project). APP_URL secret = it; APP_URL_ALT = kyabaatfacts.vercel.app + the Netlify address.
- Wikimedia Commons and Openverse often answer 429 (rate limit); NASA works. Retry slowly, one request at a time.
- Idea bank is empty; Facebook views read as 0 (excluded from perf stats).
- ElevenLabs credits: check before voicing a batch (Starter plan).
- Owner to do: tap "Apply brand to YouTube" (Bean banner); set Bean profile picture on Instagram/YouTube by hand.

## Weekly batch (owner, 11 Dec 2026: "generate 8-10 reels at once, I review all at once, once a week")
Post every day (calendar.json post_days = all 7; Autopilot too). A scheduled task ("Kya Baat Facts: weekly reel batch", Saturdays
22:37 IST, fresh session, no notifications: the owner checks the app) makes up to 8 reels by the "Next reel" procedure below, helpers
3 at a time, and leaves them in review. The owner reviews them all on Sunday; Autopilot posts approved + citation-checked reels one a day.
Limit: ElevenLabs Starter = 40k credits/month, about 4k a reel, so about 10 reels a month; daily posting needs ~100k+ (Creator plan).
When credits are low, reuse an earlier score (allowed by the music rule) and say so.

## Content analysis (owner, 11 Dec 2026: "store it in our app so we can run it again with more data")
`python3 scripts/perf_ideas.py` stores a run (per-reel numbers, breakouts, engagement, launch-week check, CONTRAST correlation and
CONTENT_FRAMEWORK.md) in perf_insights; the app's Analytics → Analysis page shows any run and compares it with the one before.
The weekly batch runs it every Saturday; on the first Saturday of the month it also updates CONTENT_FRAMEWORK.md from the runs.

## "Next reel" (owner, 11 Dec 2026)
When the owner just says "next reel": no questions. Pick the next unvoiced reel by the fair rotation (PLAN.md → Fair rotation:
the category that has waited longest; PERF.md "favoured" reels break ties), then:
1. `python3 scripts/audiopack.py pull` is NOT needed (new reel). Check ElevenLabs credits.
2. Voice: `cd studio && python3 make_reel.py narration series/kyabaatfacts/reels/<ID> api`, then `import`, `pick`, `audio` (2 takes; own score via engine/py/gen_score.py).
2b. Apply `CONTENT_FRAMEWORK.md` (owner, 11 Dec 2026): hook = the contrast in ≤15 words with a number; "Don't believe it?" proof by 3 s;
   yardstick; reveal by ~30 s; human detail + second twist; ONE comment/share/save ask; loop. Set `"contrast": 0-5` in script.json.
   Script wording may be tightened to fit (facts and sources unchanged; re-verify anything new).
3. Refine `src/shots.js` (Vox draft) to R024 quality using timeline words (`VOX.word`), capAnchors, Bean, real photos/clips (photo_find/photo_add/clip_add, NASA).
4. Stills + contact sheet → `make_reel.py render` → `scripts/pace_check.py` + loudness check → upload (render pipeline: thumb, sheet, desk, sync.py, media.py, masters.py, audiopack push) → stage review.
5. Commit + push after each step.
