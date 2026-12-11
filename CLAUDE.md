# This channel: Kya Baat Facts (mixed facts, Hindi/Hinglish narration, English on screen)
- Instagram @kyabaatfacts · YouTube @kyabaatfacts (both registered). Series folder: `studio/series/kyabaatfacts/`
  (CHANNEL.md = decisions, PLAN.md = 100 reels + 10 long videos + 400-reel roadmap, LONGFORM.md).
- **Picking up (owner, 11 Dec 2026):** read `studio/series/kyabaatfacts/HANDOFF.md` first. When the owner says "next reel", take the next unvoiced reel by the fair rotation (category waited longest; PERF.md favours break ties), voice it, refine its Vox draft to R024 quality, check, render, upload for review — no questions needed.
- 20 categories in a **fair rotation** (owner, 27 Nov 2026): no fixed weekdays; each category gets one reel per turn before any repeats, and Autopilot gives each posting day to the category that has waited longest (`channel.json → categories`, PLAN.md → Fair rotation). When a category runs out of ideas, add 3-5 more in the next batch.
- **Sources instead of verses:** this is a mixed facts channel with no single base text. Wherever the rules below say
  "verse", "base text" or `source_verse.py`, read: every claim lists its own source (publisher, title, URL) and is verified by
  reading that source, never from memory. Disputed or legendary claims are framed honestly or dropped. The opening-verse and
  quote-card rules become: show the source on screen when a claim is surprising (per-reel source links are enforced by `make_reel.py check`).
- **Proof shots:** 2-4 real photos per reel when good ones exist (owner, 27 Nov 2026: "more real pictures make it look good"; R013 is the example), `kbProof` in `series/art/brand.js`), openly licensed (Wikimedia Commons / public domain preferred), no logos, text or identifiable people; record each in `script.json → media` + research notes and credit it on screen and in the caption. Let each photo breathe (~4 s, never a quick flash) and point at what matters: `kbProof(..., { focus, zoomTo, notes: [{x, y, r, text, tx, ty, at}] })` zooms toward the detail and draws a circle/box + arrow + label on it.
- **Lots of real visuals (owner, 7 Dec 2026: "lots of real photos, if not exact then at least similar looking … don't get restricted to photos, put small clips too"):** aim for a real photo or clip on almost every shot. An exact match is best; a similar-looking real image is fine when its label says honestly what and where it is (never present a look-alike as the real thing). Short real video clips (2–6 s, no sound) go in like photos: `python3 scripts/clip_add.py <ID> <key> "File:<Commons video>"|nasa:<id> <shot> "<what>" [start] [dur] [crop]` → `CLIPS` in shots.js, played inside the proof frame by kbAuto. Sources: Wikimedia Commons (images and videos), NASA image/video library (public domain, not rate-limited).
- **YouTube playlists (owner, 7 Dec 2026):** one playlist per category (`brand/profiles.json → youtube.category_playlists`); "Apply brand to YouTube" in the app creates them and files posted Shorts; every new upload joins its category playlist automatically.
- **Motion (owner, 27 Nov 2026: "more and more motion graphics, retention holding"):** every new reel sets `const KB_MOTION = true;` (living camera with a punch on every sentence, branded whip wipes at cuts, top progress bar, beat sparkles, sunburst on "Kya baat hai!") and adds its own movement in the shots: `kbPop`, `kbWiggle`, `kbBurst` on every number landing / stamp / reveal, idle bob on characters. Something should move or change at least every 2-3 s. Kit in `series/art/brand.js` (Motion kit).
- **Vox for everything (owner, 10 Dec 2026, replaces "mix by topic"):** every new and unpublished reel, whatever the category, is made in
  the Vox cut-paper look on the shared kit (`studio/engine/art/vox.js`, PLAYBOOK 44; R024 is the reference), with the category's desk colour
  (`VOX_THEMES`). Start from `python3 scripts/vox_draft.py <ID>` and refine. Vox reels still carry real photos and clips (taped prints), the source
  on screen and per-reel citations. Published reels keep their old look (frozen).
- **Mascot "Bean" (owner, 7 Dec 2026: asked for a cuter buddy, picked "1 · Bean"):** a round brand-yellow cut-paper bean with a thin ink
  outline, big low googly eyes, blush, a hair curl, nub arms and little feet (`VOX.buddy`: idle, peek, point, hold, cheer, shock, wave;
  blinks, bobs, squishes on landing). LOCKED (`series.json → mascot`); its look changes only when the owner asks. First shown in R024 v4.
- **Published reels are frozen (owner, 10 Dec 2026):** never touch a reel whose app stage is `published` (no remakes, renders, re-uploads or source edits; PLAYBOOK 45). The tools refuse it.
- **Narrator (overrides the calm-narrator rule below):** Bunty (ElevenLabs, eleven_v4, stability 0.5), excited, chatty Hinglish like
  telling a friend; every reveal ends on the fixed clip `cast/signature/kya_baat_hai.mp3` ("क्या बात है!"). See `cast/cast.json`.
- **Content framework (owner, 11 Dec 2026):** every new reel follows `studio/series/kyabaatfacts/CONTENT_FRAMEWORK.md` (CONTRAST test for topics, contrast hook, 8 beats, one engagement ask), built from what the first 16 reels showed.
- **v2 reel rules (owner-approved):** claim-first hook (no "अरे, एक बात बताऊँ?"), easy everyday Hinglish words, loop ending that echoes the hook,
  safe-zone layout (`KB_SAFE`, `SUB_STYLE` in shots.js), caption first line ≤125 chars. Details: `studio/series/kyabaatfacts/STYLE_GUIDE.md`.
- **Music (owner, 25 Nov 2026):** every new reel gets its OWN background score: write a prompt for that reel's topic and beats (tension under the setup, a lift at the reveal, energy for the loop), generate 2 takes (`engine/py/gen_score.py R 2`), pick by the energy curve. Reuse an old score only when ElevenLabs credits run low, and say so.
- **Template PRs:** the owner allows Claude to open AND merge PRs on the `storyreel-studio` template (sync with `scripts/template_sync.py`, check it builds, merge, report the PR link).
- Brand: "Hairaan Aankhen" logo (googly eyes over the AA of BAAT), yellow #FFC83D / ink #14123A / punch #FF4B3E, Montserrat + Mukta.
  Kit in `brand/kit/`, regenerate with `python3 brand/make_kyabaat_brand.py brand brand/kit`; upload with `python3 scripts/brand.py --no-render`.

# Storyreel Studio: rules for every session

This repo makes short story reels (9:16, ~60–120 s) for ONE channel, described in `channel.json` (name, handles, language,
base text, infrastructure) and `studio/series/<series id>/series.json` (cast lock, looks, address rule, CTA).
Rules learned the hard way are in `PLAYBOOK.md`: read it; they are not optional.
If `channel.json` still says "example", run `bash scripts/setup.sh` first.

## Start of every session (~1 min)
1. `bash scripts/bootstrap.sh` (engine Python deps; ffmpeg/Playwright preinstalled in cloud sessions).
2. Read `PLAYBOOK.md`, `channel.json`, `studio/series/<id>/series.json` and the series plan (`plan_file`, default `PLAN.md`); research notes in `research/`.
3. Where things stand: the app's Timeline page, or `studio/series/<id>/reels/stages.json`.
4. To change an OLD reel: restore its recorded audio first, `python3 scripts/audiopack.py pull <ID>` (never re-record).
5. Make a reel with the **make-reel** skill (`.claude/skills/make-reel/SKILL.md`).

## Non-negotiable rules (details in PLAYBOOK.md)
- Accuracy first: every claim cites the base text, read in the text (`scripts/source_verse.py`); unsure → drop it.
- Show the actual words: quote cards for the popular version AND the base-text verse; open every reel with one verse (shot 2).
- Length follows the information; split long stories into parts (`"follows"`), never cut quotes or citations.
- Ask the owner before choosing a MAJOR character's look or voice (`series.json → major_characters`); minor ones: choose and say so.
- Calm narrator tags only; never chop a voice; every voice is ElevenLabs (`cast/cast.json`).
- English on screen (cards, subtitles, titles, covers, captions); narration in `channel.json → language.narration`.
- Endings: FOLLOW on Instagram/Facebook, SUBSCRIBE on YouTube.
- Never post or publish yourself; the owner posts from the app.
- Secrets: never ask for keys in chat; they are network secrets on the cloud environment; code uses the placeholder `proxy-injected`.
- Keep everything updated in git: commit AND push after every meaningful step, never leave untracked or unpushed work; shared changes go to the template right away.
- Merging: when the owner allows it (see the channel's CLAUDE.md), Claude opens a PR from its session branch, checks it is clean/green, merges it to `main`, and reports what was merged.
- No model IDs in commits or code. Keep the owner updated (chat + `python3 scripts/status.py set --reel <ID> --step N`).

## Layout
- `channel.json` (identity + infra), `calendar.json` (posting calendar; presets in `presets/`), `PLAYBOOK.md`.
- `studio/`: the reel engine; `studio/make_reel.py` is the CLI (new, check, narration, pick, audio, draft-timeline, stills, render, thumb, sheet, desk).
  - `engine/js` renderer (Playwright canvas), `engine/py` audio (ElevenLabs TTS + music, take picker, mixing, covers).
  - `engine/art/{rigs,sets,templates}.js`: the shared art library (figures, sets, cards). Load order per reel: reel/src > series/art > engine/art > engine/js.
  - `series/<id>/`: series.json, plan, cast/, art/ (series characters on top of the library), research/, reels/<ID>/src/{script.json,shots.js,timeline.json}.
- `src/`: the studio app (React + Vite + Tailwind; Supabase). Deploy: `bash scripts/deploy.sh` (Vercel by default; `infra.app_host`, Netlify still supported).
- `supabase/`: migrations + edge functions (studio, job, oauth); function secrets: APP_URL, GITHUB_REPO, HF_MASTERS_REPO, IG_HANDLE.
- `scripts/`: sync.py (studio → app DB), media.py, masters.py (HF masters repo), audiopack.py, cast_media.py, status.py, publish_job.py,
  source_verse.py, setup.sh (new channel), channel.py (loads channel.json), media_index.py (writes series/<id>/MEDIA.md + media.json: links to every master, audio pack and live post; run after uploads/posts).

## Full-length videos
- Full-length videos (16:9, ~10–12 min) are NEW productions, never stitched from old reels; 4–6 reels are DERIVED from each
  (self-contained beats, one drawing for both frames). Rules 22–28 in `PLAYBOOK.md`; the channel's plan and pilot go in `studio/series/<id>/LONGFORM.md`.

## Sessions
- Up to 3 reels per session (4 when they share sets/characters). Start a new session when it gets long; nothing is lost.

## Keep the template in sync (owner's rule)
- This channel repo and the `storyreel-studio` template share the engine, art library, app, backend, scripts, skills and PLAYBOOK.
  After ANY change to those (a new technique, a fix, a feature), run
  `python3 scripts/template_sync.py <storyreel-studio checkout> --commit` and push the template.
  Channel details never go to the template: they live in channel.json, calendar.json and studio/series/ (the script refuses to commit leaks).
