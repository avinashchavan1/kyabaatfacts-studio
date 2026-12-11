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
- **App moves to Vercel (owner, 11 Dec 2026)**: code ready (`vercel.json`, `scripts/deploy_vercel.py`, `infra.app_host = "vercel"`,
  project `kyabaatfacts`); api.vercel.com is on the network allowlist. Waiting for the owner to add a Vercel token as a network secret
  (host api.vercel.com, header Authorization) or as the environment variable VERCEL_TOKEN. Then: `bash scripts/deploy.sh`; set `app_url` to the address it prints; add
  `<address>/**` to the Supabase auth redirect list (shared project: ADD only, never remove the other apps' entries); set the
  APP_URL function secret to it and put the old Netlify address in APP_URL_ALT. Netlify stays as fallback (`app_host: "netlify"`).
- Wikimedia Commons and Openverse often answer 429 (rate limit); NASA works. Retry slowly, one request at a time.
- Idea bank is empty; Facebook views read as 0 (excluded from perf stats).
- ElevenLabs credits: check before voicing a batch (Starter plan).
- Owner to do: tap "Apply brand to YouTube" (Bean banner); set Bean profile picture on Instagram/YouTube by hand.

## "Next reel" (owner, 11 Dec 2026)
When the owner just says "next reel": no questions. Pick the next unvoiced reel by the fair rotation (PLAN.md → Fair rotation:
the category that has waited longest; PERF.md "favoured" reels break ties), then:
1. `python3 scripts/audiopack.py pull` is NOT needed (new reel). Check ElevenLabs credits.
2. Voice: `cd studio && python3 make_reel.py narration series/kyabaatfacts/reels/<ID> api`, then `import`, `pick`, `audio` (2 takes; own score via engine/py/gen_score.py).
3. Refine `src/shots.js` (Vox draft) to R024 quality using timeline words (`VOX.word`), capAnchors, Bean, real photos/clips (photo_find/photo_add/clip_add, NASA).
4. Stills + contact sheet → `make_reel.py render` → `scripts/pace_check.py` + loudness check → upload (render pipeline: thumb, sheet, desk, sync.py, media.py, masters.py, audiopack push) → stage review.
5. Commit + push after each step.
