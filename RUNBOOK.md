# The Most Haunted History: daily production runbook

Every scheduled run starts in a fresh session with nothing on disk. It clones this repo, follows this file, and ends by
asking James to approve the drafted posts. Nothing is published without his "yes" in the run's chat.

## Channel facts (do not change)

- Channel: The Most Haunted History. YouTube @allhauntedtales, TikTok @the.most.haunted.
- vidIQ platformAccountId: YouTube `UCog_p9UmQRxZLRU7yqVo1GA`, TikTok `_000bqJUnQAYV8m1Xch30P9_miDdfa_vBfzt`.
  Confirm both with `vidiq_social_account_list` (canPublish true) before drafting.
- Story tracker (Notion data source): `collection://4300b091-cbe6-8182-98ed-000b6565ae9c` ("Haunted History Story Tracker").
- Video hosting: the `media` branch of `jameshillhouse/haunted-history-videos` (this repo, public); raw links feed vidIQ.
- Timezone: America/New_York.

## Schedule

| Run | Makes | Post times (ET) | YouTube uploads |
|---|---|---|---|
| Mon to Sat | 3 Shorts | 6:00, 7:30, 9:00 p.m. | 3 |
| Sunday | 1 long video + 2 Shorts | long 8:00 p.m.; Shorts 6:00 and 9:00 p.m. | 3 |

vidIQ's free plan allows 3 YouTube uploads a day, counted when a post is published (scheduled uploads count on the day they are sent).
Never exceed 3 in one run. TikTok has no such cap here.

## Posting settings (chosen by James, apply every time)

- YouTube: privacy public (scheduled via publishAt), category 24 (Entertainment). Shorts titles end with `#shorts`.
- TikTok: privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated true.
- Every Short goes to both TikTok and YouTube (one draft, two destinations). The long video goes to YouTube only.
- Captions: plain, human. No em dashes. 3 to 5 hashtags, always including #truehorror and #hauntedhouse.
- Descriptions: a 1 to 2 line hook, chapters (long video), Sources list, and the line
  "Narration uses AI text-to-speech. Dialogue not quoted from records is dramatized."

## Fact standard ("standard")

- Documented cases: state facts only from sources you fetched this run; numbers, dates, names, quotes must be checked.
- Legends: allowed, framed as "the story goes", "locals say", "according to the family".
- Quotes put in a real person's mouth must be real and sourced. Invented skit lines must be obviously comic or marked "basically:".
- If a story can't be supported, set its Status to Skipped with a note and take the next one. Never guess.
- Keep violence non-graphic. Never detail suicide or self-harm methods; mention a suicide only if essential and gently.
  No minors as victims in detail. No real logos, product UIs, photos or likenesses; real people are generic cast with name labels.
- No song lyrics, no film or novel characters.

## Step 0: setup (about 5 minutes)

```bash
git clone https://github.com/jameshillhouse/haunted-history-videos.git ~/hh && cd ~/hh && ./setup.sh
```
Also load the `crayon-story-video` skill if it is available: it is the full style guide (shot grammar, text devices, Reel layout).
The kit in `kit/` is that skill's code; `lib/cast.py` is the channel's locked model sheet (host, ghosts, house, locations).

## Step 1: pick stories (Notion)

Query the tracker. Take, in this order:
1. Any row whose Post date is today (seasonal or the scheduled long video).
2. Chapter Shorts of the most recent long video, at most 1 per day (their source is in `stories/<slug>/`).
3. Standalone Shorts with Status Idea, oldest first, mixing Documented and Legend.
When fewer than 15 Idea rows remain, add 10 new candidates: use `vidiq_keyword_research` / `vidiq_outliers` on haunted and
true-horror topics for what is getting views, plus real cases and upcoming anniversaries. Add them as Idea rows with an Angle.

## Step 2: research and script

- For each story run several web searches and fetch the best sources. Put the source list in the row's Sources and Status Researched.
- Short script: 120 to 170 words, 40 to 75 s, about 14 to 18 shots. Shape: hook (stake + paradox) in the first sentence,
  "It started in..." with a place/date caption, 3 to 5 beats with one voiced line and one number card, the twist, a callback,
  then the host's CTA: "Follow for more haunted history." (vary the wording a little each day; never reuse a script).
- Long video script: about 1,200 words (8 to 9 min), cold open + 5 chapters + epilogue, same structure as `example/stambovsky_script.py`.
- Write `stories/<slug>/script_<name>.json` in the format of `kit/timeline.py` (one entry per shot; fields id, kind, note, vo, who, say, min, mood, xout).
  kind: vo | voiced | bubble | card | title | silent | mascot. Use "mood" (mystery, tense, warm, triumph) to steer the music.
- Status Scripted.

## Step 3: voice

```bash
cd ~/hh/stories/<slug> && python3 ../../kit/timeline.py tts script_<name>.json vo_<name> 2>&1 | grep -E "wav|WARN"
```
Any WARNING word is silently dropped by the voice. Add it to `~/models/kokoro-int8-multi-lang-v1_0/lexicon-xus-en.txt`
as `word phonemes` (copy patterns from similar words already in that file; check every symbol exists in tokens.txt),
also append it to `lexicon_extra.txt` in the repo, and run tts again until there are no warnings.
Voices: narrator N=16; female 3, 9, 10; male 11, 12, 13, 17. The host speaks with the narrator voice.

## Step 4: shots

Write `stories/<slug>/<slug>_shots.py`:
```python
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from shotlib import *      # brings W/H, WIDE, FY, P, S(), wrap, caption, label, gbub, popin, sleeper, the cast and kit
@b
def _r01(sh): return S(sh, house_scene(night=True) + ..., 'pull')
```
One builder per shot id (titles and black cards are automatic). Reuse `cast.py` characters (HOST via host(), ghosts via ghost())
and make new per-story cast dicts in the same style (colour faces for leads, white faces + one costume cue for side characters).
See `example/stambovsky_shots.py` for every kind of shot. Then:
```bash
python3 ../../lib/build.py <name> 9:16 <slug>_shots     # 16:9 for the long video
```

## Step 5: QA before rendering

Render stills at 70% of each shot and tile them:
```bash
python3 ../../kit/render.py $PWD/page_<name>.html sb_<name>/s --stills $(cat stills_<name>.txt) && python3 ../../lib/tile.py <name> 6 18 260
```
Look at every sheet. Fix: text off-frame or over a face, important things below 72% or above 12% of the height in 9:16,
props covering faces, unreadable cards, wrong character looks. Every number in the voice must be on screen.

## Step 6: render, sound, check

```bash
python3 ../../kit/render.py $PWD/page_<name>.html video_<name>.mp4 0 <total>
python3 ../../lib/sound.py <name>
ffmpeg -y -i video_<name>.mp4 -i final_<name>.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "<Title>.mp4"
ffmpeg -i "<Title>.mp4" -vf "fps=1,scale=150:-1,tile=11x8" -frames:v 1 qa_<name>.jpg   # look at it
```
A 60 s Short renders in about 5 to 8 minutes; render Shorts in parallel (2 at a time on 2 vCPU). The long video takes about 30 minutes in 2 chunks.

## Step 7: host the MP4s and import to vidIQ

Releases can't be created from these sessions, so videos go on the orphan `media` branch and vidIQ imports the raw file link.
GitHub refuses files over 100 MB: if the long video is over 95 MB, re-encode it with `-crf 23` first.
```bash
cd ~ && find . -maxdepth 1 -name '*:*'   # must print nothing before cloning
git clone --depth 1 -b media https://github.com/jameshillhouse/haunted-history-videos.git ~/media && cd ~/media
mkdir -p <yyyy-mm-dd> && cp "<path>/<Title>.mp4" <yyyy-mm-dd>/<title-with-hyphens>.mp4     # no spaces in names
git add -A && git commit -m "Media: <yyyy-mm-dd>" && git -c push.negotiate=true push origin media
```
Link for each file: `https://raw.githubusercontent.com/jameshillhouse/haunted-history-videos/media/<yyyy-mm-dd>/<file>.mp4`.
Call `vidiq_video_upload` with that `url`; it returns `status: ready` and an `uploadId` (tested 2026-12-08).
Then commit the story folder sources to `main` (script, shots module, vo json; no mp4/wav/png) and push, so later runs can cut Chapter Shorts.

Cleanup (Sunday run, after its posts are published): reset `media` to only its README with an orphan commit and `git push -f origin media`.
Videos already imported into vidIQ don't need the GitHub copy.

## Step 8: drafts, approval, publish

1. `vidiq_social_post_draft_create` per video with the settings above and publishAt at today's slot times (ET, ISO with offset).
   **Check the YouTube time before asking James.** vidIQ clears the YouTube destination's publishAt whenever a draft is
   edited with `vidiq_social_post_draft_update` (seen 2026-12-09 and 2026-12-10). Call `vidiq_social_post_draft_get` on every
   draft and confirm the YouTube destination's `scheduledFor` is its slot time. If it is null, run draft_update on that
   YouTube destination with publishAt, privacyStatus public and categoryId 24 together, then get it again. Do the same
   check again after any later edit, and publish only the revision returned by that last check.
   **If the YouTube time still reads back null** (seen 2026-12-11: update returns it, get shows null), do not publish
   YouTube early. Tell James in the approval message. On his "yes": publish only the TikTok destinations (publicationIds),
   then set one `send_later` reminder in this run's session per slot (6:00, 7:30, 9:00 p.m. ET). At each reminder, set that
   YouTube destination's publishAt to null (privacy public, category 24), get it, publish that revision with only the
   YouTube publicationId so it goes live at the slot, check status, and fill in Notion. Approved by James 2026-12-11.
2. Update each Notion row: Status Drafted, Post date.
3. Send James one message (SendUserMessage) listing each post: title/caption, platform, time, and a link to the release asset so
   he can watch it on his phone. Ask: "Reply yes to post them all, or tell me what to change." Then stop and wait.
4. On "yes": `vidiq_social_post_publish` each draft with its latest revision. If a slot time has already passed, move it to the
   next free slot tonight (6:00, 7:30, 9:00, 10:00 p.m.) with draft_update first. If YouTube asks for verification, send James the link.
5. Check `vidiq_social_post_status` until each destination is scheduled or completed. Put the YouTube and TikTok links in Notion
   and set Status Posted (or leave Drafted with a note if something failed).
6. On any change request: edit the script or shots, re-render only what changed, update the draft, ask again.

If James never replies, nothing posts. Leave the rows as Drafted; the next run does not re-post them.

## Failure handling

- A step fails twice: skip that story (Status Skipped, note why), make the others, and say what happened in the approval message.
- vidIQ cannot import the URL: tell James and give him the raw link to download and upload by hand in the vidIQ upload card.
- Never publish anything James has not approved in this run's chat.
