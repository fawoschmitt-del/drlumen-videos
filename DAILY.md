# Daily run – make and schedule one Dr. Lumen video

Read this whole file first, then do every step. Language of the videos: **German** (since 4 Dec 2026: script, captions,
on-screen text, CAPTION, TITLE – everything German; the voice is Piper "Thorsten"). Length: **at least 65 s** (aim 70–90 s).

## 0. Setup
    bash setup.sh

## 1. Pick a topic
Open `topics.md`. Pick the most surprising question from the backlog that is NOT in "Done"
(you may also invent a better everyday question; it must not repeat a done one). Keep it family-friendly,
nothing medical-advice-like, nothing political. Write the topic as a German question in topics.md.

## 2. Research (mandatory)
Use WebSearch/WebFetch. Find at least 3 reliable sources (universities, peer-reviewed papers, NASA/NOAA/USGS/NIH,
established science outlets). Every fact in the script must be backed by a source. Prefer one or two
"wow" facts (a number, an experiment, an animal). If something is disputed, say so or leave it out.

## 3. Write the episode: `episodes/<slug>.py`
The slug must not clash with a module name (voice, explainer, publish, lumen3d, shapes, b3d, piper).
Copy the structure of `episodes/erinnerung.py` (the German reference for style, pacing, opening and 2D cards).
- `TITLE` (German question), `SLUG`, `CAPTION` (punchy German first line that teases the surprise + 5–6 hashtags, include
  #wissen #wusstestdu #lernenmittiktok), `SOURCES` (list of URLs), `BEATS` = list of `(visual_key, arms, text)`;
  arms: down / point / shrug / up.

### DAS VIDEO DARF NICHT LANGWEILIG SEIN – rules (the owner complained the old openings were weak)
1. **Beat 1 = Hook (max. 2,5 s, one sentence, ≤ 10 words).** A bold, surprising claim or a thing the viewer can try
   RIGHT NOW, said straight to "du". It must create an itch: the viewer has to know why.
   Good: "Dein Gehirn hat deine Babyerinnerungen *nicht* gelöscht." / "Du kannst dich nicht selbst kitzeln. Probier's."
   / "Zwiebeln führen einen *Chemiekrieg* gegen dich."
   Bad: a slow question ("Was ist deine erste Erinnerung? Denk mal nach."), "Heute geht es um...", greetings.
   Visual: `BIG:LINE|LINE|LINE` (giant words, 2–4 short lines, each line starting with a word that is spoken).
2. **Beat 2 = the twist / the craziest fact as a teaser** (a number, an experiment, an animal), max ~12 words.
   Don't explain yet – make them stay.
3. **Beat 3 = Lumen + follow, ONE line, always this shape:**
   `('intro', 'up', "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*.")`
   There is NO follow line at the end any more.
4. Then the explanation: short punchy sentences (max ~15 words per beat), "du", spoken German (no Amtsdeutsch,
   no "heute lernen wir"). Every 2–3 beats something new happens: a number, an experiment, a twist ("Jetzt wird's verrückt...").
5. Mark 1 key word per beat with `*asterisks*` (the whole word, e.g. `*Lernmaschine*`) – pink caption, camera punch,
   impact sound. Not more than one per beat.
6. Pay off the teaser near the end. The LAST beat is a one-line callback joke / punchline (visual `outro`), nothing after it.
7. 200–260 words → 65–85 s. Write numbers as German words ("sechsundzwanzig", "ein Fünftel einer Sekunde").
   The voice reads German phonetics: for English names write how a German would say it or avoid them
   (e.g. "an der Uni Yale" is ok, but no long English phrases).
- Visuals are **2D cards** drawn with PIL (functions `v_<key>(lt, b)` + `VISUALS = {...}` in the episode, exactly like
  `episodes/erinnerung.py`; helpers in shapes.py / explainer.py). All text on the cards in German (ä ö ü ß work).
  The keys `intro` (Dr. Lumen + "+ FOLGEN" button) and `follow` exist already. Dr. Lumen and the stage are 3D
  renders from cache3d/ – nothing to do for them.

## 4. Preview and check
    python explainer.py <slug> preview      # -> out/<slug>/preview.png
Look at the preview with the Read tool. Fix anything clipped, overlapping, unreadable or ugly, then preview again.

## 5. Render
    python explainer.py <slug>              # -> out/<slug>/<slug>.mp4 (~3–5 min)
Check with ffprobe: duration >= 65 s, 1080x1920, has audio. Look at stills of the first 3 seconds and 3 later moments
(ffmpeg -ss). The first frame must already show big text – no empty start.

## 6. Publish the file
    python publish.py out/<slug>/<slug>.mp4 drlumen_<slug>.mp4
It prints the public URL (raw.githubusercontent.com/.../media/videos/...).

## 7. Schedule in Buffer (organization "My organization")
- organizationId `6b07ead9dd55bfceaae3d5bf`
- TikTok @editor_73902: channelId `6b07ebca8541f09ecbac83e4`
- YouTube "Hans peter": channelId `6b0812448541f09ecbadfd9e`
- Post time: **18:00 Europe/Berlin** (German audience, after work). Use get_account for currentTime
  and the right UTC offset (+01:00 in winter, +02:00 in summer). mode `customScheduled`, schedulingType `automatic`.
- TikTok: text = CAPTION, assets = [{video: {url}}], metadata.tiktok = {title: TITLE, isAiGenerated: true}
- YouTube: text = CAPTION (+ a line "Quellen:" with the URLs), assets = [{video: {url}}],
  metadata.youtube = {type: "short", title: TITLE + " #shorts" (max 100 chars), categoryId: "27", isAiGenerated: true,
  madeForKids: false, privacy: "public"}
- Don't create a second post if one for this episode already exists (list_posts first). If a post is already
  scheduled at that 18:00 slot on a channel, use the following day's 18:00 instead (one video per day).
- **Backlog check first (before step 1!):** list_posts with status scheduled. The Buffer free plan allows max. 10 scheduled
  posts per channel. If a channel already has 10 or more scheduled posts, do NOT make a video today: just report
  "Vorrat voll (N Folgen geplant bis <letztes Datum>)" and stop. Otherwise schedule the new video on the 18:00 slot of the
  day AFTER the last scheduled post (or the next 18:00 if nothing is scheduled) (so the queue stays one video per day without gaps or doubles).

## 8. Save
Add the episode to the "Done" table in `topics.md` (remove it from the backlog), then
`git add -A && git commit -m "episode: <slug>" && git push origin main`.

## 9. Report
Send a short notification: topic, length, scheduled time, and anything that went wrong.
If any step fails and can't be fixed, still save what you have, and report the failure clearly. Never post a video
that is shorter than 60 s or that you haven't checked.
