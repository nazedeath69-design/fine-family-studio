# The rule book for every Short on LifeOfTravelerOG
Final version, 26 December 2026; length and opening changed by the director the same day. It replaces the hook plan, the playbook and every other list of Shorts rules. If another file disagrees, this one is right.

**One sentence:** a stranger sees within one second that something is wrong, wants to know one thing, gets something new every few seconds, and finds out only in the last shot.

- **Part A is fixed.** Only the director changes it.
- **Part B is our best knowledge so far.** Our own numbers may change it.
- Order of work: C (sheet) → make it → D (gate) → E (upload) → F (learn).

---

## A. Fixed rules (the director's)

| | Rule |
|---|---|
| Hero | Wren (he/him) in every video, drawn only from `cast/wren.py`; `cast/lock.py` must pass |
| Length | **25 to 35 seconds**, fast (director, 26 Dec 2026; replaces 50 seconds and longer). Aim for about 30. One story step less, never faster speech |
| Shape | One big question at the start, answered only at the end, several hooks in between |
| Danger | **Show it, don't tell it** (director, 26 Dec 2026). The danger is on screen in nearly every shot and does something: chases, reaches, grabs, pulls. The picture carries the story, the voice only adds what can't be seen |
| Series | Three Shorts, then the long film. Part 1 shows the danger, Part 2 leaves a clue, Part 3 answers and opens the film |
| Opening | **No rewind** (director, 26 Dec 2026). The story starts at its first wrong moment and only runs forward. **The first picture comes back** as the last one, and then means something else |
| Each part | Makes sense to somebody who never saw the others |
| Comments | They never decide the story. No votes anywhere |
| Camera | Steady. No shake, whip pan, quick zoom or tilt. No flashes |
| Look and movement | **As in The Whistler Part 1** (director, 26 Dec 2026): real light and materials, and a body with weight, whose knees and elbows never bend the wrong way. How: B9 |
| Horror | No gore, no blood, no bodies or bones, no gasps or breathing noises |
| Voice | Wren's own free voice, acted: every line gets a direction (`act` in `lines.json`: panic, haste, dread, relief) and `cast/act.py` speaks it (27 Dec 2026). ElevenLabs is allowed by the director but costs a subscription |
| Sound | Real recordings, and the director's own effects; credited in the description |
| Music | **The creepy music box ("Nyctophobia", CC BY 4.0) and the director's six suspense effects, quiet, and the picture on their beat** (director, 27 Dec 2026). Only music whose licence we have read on its own page; its credit line goes in the description. Never over a voice, an effect or the danger's own sound. How: B6 |
| Three loops | **Hook, intensifier, rehook in every Short** (director, 27 Dec 2026). When: B1 |
| Originality | No copyrighted characters or styles. No two stories on the same pattern (`brand/CHANNEL.md`, section 2) |
| Mark | `LifeOfTravelerOG` on every video, spelled exactly so |
| Tags | At most 3 hashtags, counting `#shorts` in the title, and at most 3 YouTube tags |
| Upload | Only when the director asks for that video, with visibility and AI label chosen by them. Published videos are never changed or deleted without asking |

---

## B. How we build it

### B1. The clock

| Second | What must be there |
|---|---|
| **0** | Something is already wrong. **Wren's face, big, and the danger readable beside or behind him**, both moving a little. **The most frightening picture of the Short that gives no answer away is already on screen in the very first frame**, not only hinted at. A real sound from the scene, or his voice, at 0:00.0 |
| **by 1** | The big question on screen, 3 to 6 words, covering nothing that matters. With the first caption it tells a viewer without sound what is at stake |
| **by 4** | Wren has said what is wrong, in one sentence |
| **by 5** | A new event. The viewer sees the danger before Wren does. The progress sign is on screen |
| **by 8** | First turn: the story is not what it seemed |
| **about 13, 19, 25** | A bigger turn each time: a clue that proves false, a choice with a price, something that makes it worse |
| **never over 3 s** | Without something new to see or hear |
| **last 3 to 5 s** | The big question is answered in the picture, clear without sound. The last shot leads back into the first (exception: a last part that opens a film may end on the film's first sign). Stop at once |

**The three loops** (director, 27 Dec 2026, after a slide by @aictchmarketing; how much they help is their claim, not measured by us):

| Loop | When | What it does |
|---|---|---|
| Hook | 0 to 5 s | opens the big question, in the picture and on screen |
| Intensifier | 5 to 15 s | the same question gets worse with every shot. No side story, no explaining |
| Rehook | the shot nearest the middle, about 14 to 16 s | **a second, new question on screen**, 2 to 4 words, in the same yellow letters as the first, for 1.3 to 2 seconds. It is answered before the big one |

Examples: "Whose hat is that?" (`07_quiet`), "Where is he?" (`08_umbrella`), "Why run at it?" (`09_headlights`). It must not cover the danger, a face or the progress sign.

**Seconds 4 to 9 are where we lose most people** (seen again in the diagnosis of 26 Dec 2026). No walking, no clock, no "I was alone", no dark picture there. **From second 4 to 8 the danger is never out of the picture for more than a quarter of a second, comes nearer, and the first turn begins there.** Check it with a strip of every 5th frame of these seconds.

**The first picture comes back (instead of a rewind):** nothing is told twice and nobody is sent back in time in the seconds where most people leave.
- Second 0 is the real beginning of the story: the first thing that is wrong, seen on his face and beside him.
- What the viewer takes it for is not what it is. Don't explain it there.
- The last shot is the same picture, now with its true meaning, and the last line answers the big question. It ends exactly where the first picture begins, so the Short runs on without a seam.
- One small thing in the first picture fits only the true meaning (in "The Whistler": nobody is whistling).

### B2. Two kinds of "new"
- **Small, every 3 seconds at most:** shot size, angle, light, a step of the counter, a new sound. By a cut or a slow move.
- **Big, four times:** the turns in the clock (8, 13, 19, 25 s). A small change can't replace a big one.
- Shots of about 2 seconds, none over 3. At least one shot in the second half is pure action, without a word.
- When Wren feels safe, the viewer sees the danger right behind him.
- No still picture, display or text for more than 1.5 seconds without a small movement in it.

### B3. Words
- 60 to 80 spoken words for 25 to 35 seconds. No line over 13 words. (The pace of our last Shorts, not a proven best number.)
- The first sentence is about "you" or "I" and holds the wrong thing itself. No names, no greeting, no "last time".
- Every sentence has its own picture that acts it out.
- A sentence that only explains goes out, or into a prop or the display.

### B4. The question and the answer
- One that only this story can answer. A deadline makes it stronger.
- Always answered. A small new question may stay open for the next part or the film.
- Never the same kind of question twice in a row.

### B5. Picture
- One subject per shot, bright against dark. No small figure in the dark where it matters.
- Faces and eyes in the upper middle. Captions in **one** lane in the lower third for the whole Short; they move only if they would cover the action.
- Keep the right 15% of the width free between 45% and 85% of the height (YouTube's buttons), and the bottom edge, where YouTube puts the channel name and the title. Check both once on a phone.
- **The progress sign** (notes, floors, lamps, a count) moves only when the story moves, and always brings the danger nearer. A different kind for every story.
- The opening always follows the same idea, never the same picture: other place, other side, other danger. Otherwise our Shorts look copied from each other.

### B6. Sound
- Three layers: a soft bed of the place, crisp sounds for actions, a low or sharp hit only at the turns.
- **Music, effects and beat: `engine/beat.py`** (one beat = 14 frames; files and rights: `music/CREDITS.md`).
  - `gaps()` moves the pauses between the lines a little, so that every cut falls on a beat or half beat and the film ends on a beat. Reveals go to the nearest half beat. Never move the voice faster.
  - The music box alone under the hook, talking and hiding; the same tune with drums (`DRUMS`) for running, pulling and the biggest scare. The tune itself plays on.
  - It stops where the story goes silent (the Whistler close by; the light gone). It sinks with everything else before the biggest scare and comes back on it.
  - `cue()` for the six effects, each on something the viewer sees: stab = a shock, timpani = into a run, swell = a reveal, creak = it moves, riser = ends just before the biggest scare, tadam = the biggest scare, once a Short.
  - Few sounds at a time: no second music, drone, heartbeat or other hits on top.
  - Music about 18 dB under the voice, measured from 150 to 4000 Hz.
  - On the beat means cuts and actions. No zoom punches, shakes or flashes.
- Near silence for about half a second before the biggest scare.
- A wrong or second voice sounds different by filter first (many phones play mono), then by timing and side.
- Loudness −14 LUFS, peak under −1.5 dB.

### B7. Ending
- No "to be continued", no black card, no trailing silence, no "comment below".
- It ends on a sting, a contradiction or half a sentence that runs into the opening. The last part before a film may end on the film's first sign instead.
- One small thing in the first 3 seconds makes sense only the second time.
- Not more than 0.4 seconds after the last word: the very end is the second place where people leave. The last line is a cliffhanger, never an outro or "full story on my channel"; the way to the film is the Related video (E).

### B8. Topic and title
- **Lane:** ordinary things you meet alone at night that turn wrong.
- Before a new story, look at what people watched on YouTube in the last week, and count how many SMALL channels got through, not only the biggest hit. Early beats perfect.
- The title holds the word people type (whistle, night bus, lift) and our own twist, and makes sense alone. It may end on what it is ("| Animated Horror"), after the frightening part, never before it.
- It doesn't begin like any of our last five titles. No "Never...", no copied formula.
- "Part 1" goes at the end of the title or in the description. One numbering per series.

### B9. Movement, light and materials
The example to copy from is `07_quiet/` (`wall.py` for the shots, `make.py` for `frame()` and the step sounds).

**Movement: `cast/body.py`.** Every full-body shot from the side uses his skeleton. Pick the moments the story has:

| Moment | What the body does |
|---|---|
| Startle | head first, then shoulders up and elbows bent, then the knees |
| Starts to run | sinks down and back over the rear foot, then pushes off, chest first |
| Runs, walks | shoulders turn against the hips; tired = lower, heavier, slower |
| Stops | a foot planted ahead, body leaning back over it, then swings on; out of breath: hands on his knees |
| Hides | small, low, a hand up beside his face, never over it |
| Is grabbed | the caught part stops, the rest runs on under it, then he swings round |
| Pulls against something | jerked forward first, then hips low and back, leaning away from it |

- A foot on the ground stays where it is, except while he is dragged. When he changes his stance, he lifts the foot.
- Step sounds are read from the frames in which a foot lands (`lands()` in `07_quiet/make.py`), never from a fixed beat.
- Nothing gets a rubber bend: no warping of a finished figure instead of moving its joints.
- Still missing: a skeleton for running towards the camera. Keep such shots short.

**Light and materials: `engine/light.py`.** `begin()` before the shot, `grade()` after it, text on top. Normal maps, soft shadows, dark where things touch, light in the air, glow round lamps, ACES; each material with its own roughness and shine.
- Surfaces are worn: cracks, chips, damp, dirt, puddles. No holes that look like a face.
- Puddles show the place, never Wren: a scrap of red coat looks like blood.
- After lighting look at the red patch on his knee and at his skin: neither may glow.

---

## C. The sheet: fill in before anything is drawn

```
Story in one sentence:
What people are watching that it fits (link, date):
Different from the last two stories in (3 of: opening, place, what the danger wants, telling, ending):
Big question (3 to 6 words):            Answer, as a picture:
Frame 1: Wren's face + danger where?    Sound at 0:00.0:
Hidden thing in the first 3 s:          Progress sign, and what moves it:
Event by 5 s:                           Turn by 8 s:
Turn at 13 s:         19 s:             25 s:
Second question, halfway (2 to 4 words): Its answer, at second:
Last shot, and how it leads into frame 1 (or into the film):
Small question left open (for the next part or the film):
Title:                                  Searched word in it:
This one tests (one thing, two at most):
```

A script goes to the director only when no line is empty.

---

## D. The gate: before it is sent or uploaded
One "no" means fix it first. If it goes up all the same, by the director's choice, write that in `UPLOAD.md`.

**A stranger's look** (somebody, or a fresh helper, who doesn't know the story, watching once)
1. Do they say within 1.5 seconds what is wrong?
2. Can they name the question and the answer?
3. Did they find no stretch over 3 seconds with nothing new, or without the danger?

**Measured**
4. 25 to 35 seconds; danger in the picture from second 4 to 8 (B1); at most 0.4 s after the last word; sound from 0:00.0; no silence at the end; no still picture over 1.5 seconds?
5. Loudness and peak right, lock passes, spoken words match the captions?
   `python3 engine/check.py <video>` measures 4 and 5, except the sound in the first and last moment; compare the words it heard with the captions yourself.

**Looked at, frame by frame**
6. Captions, question, display, watermark and YouTube's buttons free of each other, and no face or danger hidden behind them?
7. No shake, flash, gore or gasp? Every cut on the beat, and the second question on screen halfway?
   Every shot in which he moves: `engine/motion.py`. Knees, elbows, planted feet, weight, right?

**The upload text**
8. Title unlike the last five, with the searched word?
9. At most 3 hashtags and 3 tags, sounds credited, no vote anywhere?

---

## E. Upload
- Title, description with credits and film link, thumbnail (Wren left, danger right, few words).
- **Upload the `_4k.mp4` file** (2160x3840, made by `engine/short.py` beside the 1080p one, which is for the other apps). Moving dots and speckles eat the data YouTube gives a Short, and then the whole picture goes soft: `calm()` melts the dots; keep the ground quiet in every running shot (27 Dec 2026). Right after an upload YouTube shows a low version first: judge the picture when 1080p is in its quality menu.
- One Short a day, so that each can show what it does. The hour hardly matters.
- **Pinned comment:** one precise thing to spot or guess ("When did you see him first?"). Never "Thoughts?", never a decision about the story.
- **Related video is set on EVERY Short on upload day** (YouTube Studio, by hand), older ones too: it is the only way from a Short to a film. **The order is fixed (director, 26 Dec 2026): Part 1 → Part 2 → Part 3 → the long film.** No part skips ahead to the film. If the next one isn't out yet, set the newest film for now and change it on the day the next one comes out. Links in a Short's text can't be tapped.
- One version only. Other cuts stay archived, never uploaded, never deleted.

---

## F. Learn: two days later
Read in this order, and compare with our own Shorts. YouTube publishes no pass mark. Fix the first weak spot that is true, not the one that is the most fun to fix: **not shown** (topic, title) → **swiped away** (first second) → **gone by second 9** (B1) → **drifts off** (story).

| We see | Weak spot | Next Short |
|---|---|---|
| Few stay at the start | first second, title | another opening |
| Many stay, steep fall in the middle | pace, explaining | cut that kind of moment |
| They watch to the end, few likes or comments | the payoff, the question | a stronger turn |
| More length, same seconds watched | the added part | shorter, or more story in it |

- Change one thing per Short, two at most.
- Test openings by switching between "broken rule first" and "strange result first" from Short to Short. Never upload two cuts of the same one.
- When a rule in part B keeps losing, show the director the numbers and change it here. Private numbers never go into this public repo.

---

## Why these rules: how sure are we?

**Seen in our own first five Shorts** (few videos, so hints, not proof)
- The three best openings had Wren's big face with the danger beside him. A sign or a calm face alone did worse.
- Most viewers leave at the very start, then between seconds 4 and 9. After about 20 seconds few do, until a black end card.
- Longer Shorts were not watched for many more seconds.

**Found by others** (most of the newer web studies could only be read as search summaries, not in full)
- "Viewed or swiped away" does in the feed what clicks do for long videos ([YouTube](https://blog.youtube/creator-and-artist-stories/renes-top-five-march-4-2024/)).
- 43 of 46 very popular animated Shorts move in the first second ([study](https://cleancapture.co.uk/animated-shorts-hook-study)); they were all winners, so this doesn't prove it is the reason.
- People go back to what was left unfinished ([2025](https://doi.org/10.1057/s41599-025-05000-w)), and a tease without an answer annoys them ([five experiments](https://publikationen.bibliothek.kit.edu/1000173533/154426122)).
- Suspense narrows attention onto the story ([2017](https://control.gatech.edu/wp-content/uploads/pubs/Bezdek-et-al-2017-Bio-Psych.pdf)). People speed up near a goal ([2006](https://business.columbia.edu/sites/default/files-efs/pubfiles/1200/goalgradient.pdf); not tested with videos).

**Open questions**
- **Length.** Two newer studies favour Shorts under 30 seconds ([16,537 videos](https://www.overseeros.com/blog/best-youtube-shorts-length), [10,827 Shorts](https://virlo.ai/data/how-long-should-a-youtube-short-be)); an older one favours 50 to 60 ([5,400 Shorts](https://threadreaderapp.com/thread/1646898356419981315.html)). The director chose 25 to 35; we watch the seconds.
- Whether the returning picture, the loop or the hidden detail help at all.

## What was in conflict, and what we decided

| Conflict | Decision |
|---|---|
| 20 to 30 s (playbook) or 50 s and longer (old rule) | 25 to 35 s (director) |
| Rewind in Part 1, but people leave at 4 to 9 s | No rewind; the first picture comes back at the end |
| Something new every 3 s, or four big hooks | Both: small ones and big ones, B2 |
| The counter must keep moving, or only with the story | Only with the story; so the story has to move |
| First line about "you", or Wren's "I" | Either, if the wrong thing is in it |
| A question of 3 words, or a line of 5 to 9 | Short question plus first caption, read together |
| Same strong opening each time, or always different | Same idea, different picture |
| Searched words, or titles unlike each other | The word anywhere in the title, not always first |
| Two versions of a Short to test, or no duplicates | One version; test from Short to Short |
| Debate questions, or no votes | Something to spot or guess, pinned only |
