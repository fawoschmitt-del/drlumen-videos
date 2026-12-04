# Daily run – make and schedule one Dr. Lumen video

Read this whole file first, then do every step. Language of the videos: **English**. Length: **at least 65 s** (aim 75–100 s).

## 0. Setup
    bash setup.sh

## 1. Pick a topic
Open `topics.md`. Pick the most surprising question from the backlog that is NOT in "Done"
(you may also invent a better everyday question; it must not repeat a done one). Keep it family-friendly,
nothing medical-advice-like, nothing political.

## 2. Research (mandatory)
Use WebSearch/WebFetch. Find at least 3 reliable sources (universities, peer-reviewed papers, NASA/NOAA/USGS/NIH,
established science outlets). Every fact in the script must be backed by a source. Prefer one or two
"wow" facts (a number, an experiment, an animal). If something is disputed, say so or leave it out.

## 3. Write the episode: `episodes/<slug>.py`
The slug must not clash with a module name (voice, explainer, publish, lumen3d, shapes, b3d, bpy).
Copy the structure of `episodes/babymemory.py` (the reference for style, pacing and the 3D scenes).
- `TITLE`, `SLUG`, `CAPTION` (punchy first line that teases the surprise + 5–6 hashtags, include #science #didyouknow
  #learnontiktok), `SOURCES` (list of URLs), `BEATS` = list of `(visual_key, arms, text)`; arms: down / point / shrug / up.

### THE VIDEO MUST NOT BE BORING – rules
1. **Hook (beat 1, first 2–3 s):** a situation everyone knows OR something the viewer should try right now, said
   directly to them ("Look at your fingertips after a long bath.", "Hold your breath. Now try to..."). Use the visual
   `BIG:LINE|LINE|LINE` (giant stamped words, 2–4 short lines, each line starting with a word that is spoken).
2. **Beat 2:** the surprising result / the weird fact ("Nothing? Almost nobody on Earth can do it.").
3. **Beat 3 – open loop:** tease the craziest fact of the video and promise it ("...but there's a robot that... Stay till the end.").
4. Intro is ONE short line: `('intro', 'up', "I'm Doctor Lumen. Let's crack this.")`. No long title beat.
5. Short punchy sentences (max ~15 words per beat), talk to "you", no lecture tone, no filler ("today we will learn").
   Every 2–3 beats something new happens: a number, an experiment, an animal, a twist ("But here's the crazy part...").
6. Mark 1 key word per beat with `*asterisks*` – it gets a pink caption, camera punch and an impact sound.
   Not more than one per beat, otherwise it loses its effect.
7. Pay off the open loop near the end, then a one-line callback joke, then
   `('follow', 'up', "Follow for a new everyday mystery, every single day!")`.
8. 230–290 words → 65–85 s with the fast voice. Write numbers as spoken words ("a fifth of a second").
- Visuals are **3D, rendered in Blender** (`b3d.py`). The keys `intro` and `follow` exist already. For every other key
  write one small 3D scene function in the episode file and export them in `SCENES3D`
  (the reference is the bottom of `episodes/babymemory.py` – copy its style):

      def s_onion(S):                       # S = stage; every helper of b3d.py is S.<name>
          S.headline('ONION GAS')           # big 3D title at the top of the floating board
          o = S.sphere((0, -0.3, -0.6), 1.2, S.plastic(S.PURPLE))
          S.wobble(o, S.frames, 10, 2)      # gentle motion (bounce / wobble / spin / key)
          S.label('tears!', (2.6, -0.6, -1.8), 0.8, S.CYAN)
      SCENES3D = {'onion': s_onion, ...}

  Stage space: x -4..4, z -2.6..1.7 below the headline, y = depth (props between y -1.5 and 0.6; the board is at y 1).
  Ready-made 3D props: face, baby, person, brain (lit=[...]), lock, key3d, frame_pic, star, check, cross, qmark, mouse,
  rays, number, arrow, bar, box, sphere, cylinder, cone, torus, tube, text. Materials: S.plastic(col), S.glow(col),
  S.metal(). Colours: S.INK YEL PINK CYAN GRN WHITE RED ORANGE PURPLE GREY SKIN BROWN BLUE.
  Rules: one clear idea per scene, 1–4 props, big readable words (labels ≥ 0.62, the headline fits automatically),
  bright colours. Each clip is 16 frames and plays forward/backward; use S.once = True to play once and hold.
  The same key on two beats in a row keeps the same clip. `BIG:` hook lines are rendered as 3D text automatically.
  Do not write 2D card functions (`VISUALS`) any more; a key without a scene falls back to a plain keyword card.

## 4. Preview and check
    python explainer.py <slug> preview      # -> out/<slug>/preview.png (renders the first 3D frame of every scene, ~5 min)
Look at the preview with the Read tool. Fix anything clipped, overlapping, unreadable or ugly, then preview again.

## 5. Render
    python explainer.py <slug>              # -> out/<slug>/<slug>.mp4 (Blender renders the rest of the 3D frames first, ~15–25 min)
Run it in the foreground with a long timeout (up to 600000 ms); if it times out, just run the same command again –
finished 3D frames are kept and skipped.
Check with ffprobe: duration >= 65 s, 1080x1920, has audio. Look at stills of the first 3 seconds and 3 later moments
(ffmpeg -ss). The first frame must already show big text – no empty start.

## 6. Publish the file
    python publish.py out/<slug>/<slug>.mp4 drlumen_<slug>.mp4
It prints the public URL (raw.githubusercontent.com/.../media/videos/...).

## 7. Schedule in Buffer (organization "My organization")
- organizationId `6b07ead9dd55bfceaae3d5bf`
- TikTok @editor_73902: channelId `6b07ebca8541f09ecbac83e4`
- YouTube "Hans peter": channelId `6b0812448541f09ecbadfd9e`
- Post time: the next **01:00 Europe/Berlin** (= 7 pm US East / 4 pm US West). Use get_account for currentTime
  and the right UTC offset (+01:00 in winter, +02:00 in summer). mode `customScheduled`, schedulingType `automatic`.
- TikTok: text = CAPTION, assets = [{video: {url}}], metadata.tiktok = {title: TITLE, isAiGenerated: true}
- YouTube: text = CAPTION (+ a line "Sources:" with the URLs), assets = [{video: {url}}],
  metadata.youtube = {type: "short", title: TITLE + " #shorts" (max 100 chars), categoryId: "27", isAiGenerated: true,
  madeForKids: false, privacy: "public"}
- Don't create a second post if one for this episode already exists (list_posts first). If a post is already
  scheduled at that 01:00 slot on a channel, use the following day's 01:00 instead (one video per day).
- **Backlog check first (before step 1!):** list_posts with status scheduled. The Buffer free plan allows max. 10 scheduled
  posts per channel. If a channel already has 10 or more scheduled posts, do NOT make a video today: just report
  "Vorrat voll (N Folgen geplant bis <letztes Datum>)" and stop. Otherwise schedule the new video on the 01:00 slot of the
  day AFTER the last scheduled post (so the queue stays one video per day without gaps or doubles).

## 8. Save
Add the episode to the "Done" table in `topics.md` (remove it from the backlog), then
`git add -A && git commit -m "episode: <slug>" && git push origin main`.

## 9. Report
Send a short notification: topic, length, scheduled time, and anything that went wrong.
If any step fails and can't be fixed, still save what you have, and report the failure clearly. Never post a video
that is shorter than 60 s or that you haven't checked.
