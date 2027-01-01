# Production list (from the director's "Master Production Directory", 1 Jan 2027)
What the directory asks for, and where it lives with us. Craft rules with sources: `RULES.md`. ✔ = built in, ☐ = look at it in every scene.
Where the two disagree, the director's earlier choices win: no breath or gasps, nothing shrill, no gloss or lines over the picture, no gore, screen crack once per film, no votes in comments, no paid tools.

| Area | What we hold to | Where (`../sealed_1000/`) |
|---|---|---|
| 1 Movement | ✔ wind-up, overshoot, cloth and hair late, eased starts and stops, breathing; ✔ feet locked, toes never in the floor, heel rolls over the ball of the foot; ✔ small eye jumps about every second (1 Jan) ☐ readable as a black shape | `anime.py` (`figure`, `sole`, `head`), `cloth.py`, `../sweeper/fight2.py` |
| 2 Body and hands | ✔ force runs foot, hip, chest, arm; ✔ landing bends the knees ☐ fingers really close round what they hold; the eyes look first, then the head, then the body; tired people sink | `fight2.pose`, `reveal.fist`, `fame.palm` |
| 3 Fights and powers | ✔ freeze on contact, recoil, stagger; a charge before, a cost after (one seal, one knock) ☐ every attacker warns before the blow | `finish.py`, `team.py`, `king.py` |
| 4 Breaking things | ✔ craters, slabs, stones that fall and stay lying, dust, ring of air ☐ rubble still lies there in the next shot | `rubble.py`, `battle_fx.py` |
| 5 Picture | ✔ coloured thin lines, two flat steps of shade, warm light and cool shadow, paper grain 2.2 %; ✔ a thin edge of light on dark figures at night (`places.RIM`, 1 Jan: a new night fills in its colour) ☐ the hero stands out from the background; low, high, close, over the shoulder: never the same angle three times in a row; named attack = stance, silence, card, release, hold | `brand.py`, `places.py`, `names.py` |
| 6 Sound | ✔ near silence before every great blow, music steps aside for voices, -14 LUFS, peak under -1, works on one speaker | `score.py`, `part*_score.py`, `../sweeper/mixdown.py` |
| 7 Story | ✔ question at the start, answered late; twist near 30 % (the golem, 6:55) and 60 % (the wedding dance, 12:00) ☐ a small reward every 5 to 10 s; every win costs something; "but" and "therefore", never "and then" | `SCRIPT_3.md` |
| 8 Cutting | ✔ cuts on movement ☐ sound of the next scene starts early, or the old one lasts, when the place changes | `part*_anime.py` |
| 9 AI video | not used (director: no credits). The prompt template is for later | |
| 10 Order | ✔ look of each person fixed in code; licences beside every sound and font ☐ same hand, weapon, injuries, weather, time of day and number of seals across every cut | `hero.py`, `weapons.py` |
| 13 Series | ☐ colours tell the feeling: cold and grey when alone, amber when his power leaks; title and thumbnail with one open question; after 48 hours note hook, average watch time, the exact second people leave, and one fix | after upload |

## Before it goes out
1. `python3 qc.py film.mp4` (length, cuts, still pictures, loudness, one-speaker test, silence before the blows).
2. First 3 seconds: already in the middle of something, and what is at stake can be seen without sound.
3. Nothing stands still for a second unless the scene wants it; a small reward every 5 to 10 s; a new turn near 30 % and 60 %.
4. The hero is readable on a phone, at night too. Subtitles cover no face; in a Short they stay clear of the buttons below and on the right.
5. Every cut: same hands, weapon, hat, seals, wounds, rubble, weather.
6. It ends on the strongest picture. A Short: the last second leads back into the first.
7. Licences and credits are in the description.

## Prompt template (only if the director allows paid AI video one day)
Who (locked look, colours, what is in which hand) + what happens (wind-up, blow, recoil, cloth late) + camera (one move) + effects + finish (coloured thin lines, two-step shade, muted middle tones, paper grain) + not: jitter, boiling lines, cardboard movement, extra fingers, changing proportions, neon.
