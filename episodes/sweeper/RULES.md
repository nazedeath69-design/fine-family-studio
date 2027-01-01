# How we make a fight (28 Dec 2026)
Short rules from the research, and where each one lives in the code. ✔ = page read in full; the others only through a search summary.

**Body**
- Power travels: rear foot, hip, chest, arm, weapon. Never all at once. The body almost stops before the fast part ([Cascadeur ✔](https://cascadeur.com/blog/general/separation-and-compensation-principle-in-strikes-animation), [Dinu & Louis 2020](https://www.frontiersin.org/articles/10.3389/fspor.2020.598861/full)). `fight2.pose`
- Slow and strong: step, then strike. Quick and light: step and strike together, body turning against the arm (same page).
- Exception: a straight punch may start everywhere at once, as long as the speed still peaks hip first, arm last ([Fuchs 2018](https://scholar.lib.ntnu.edu.tw/en/publications/kinematic-analysis-of-proximal-to-distal-and-simultaneous-motion-/)).
- The weight moves smoothly, also when the weapon doesn't. Cloth and hair come late. `fight2.wind`
- After every strike the body goes slightly past its rest pose and comes back ([Slynyrd ✔](https://www.slynyrd.com/blog/2024/11/25/pixelblog-53-punches-and-kicks)).

**Pixel animation**
- One smear per swing, two colours. No white flash on snow. 3 to 8 bits of debris for a light hit, a burst only for a break ([GamineAI ✔](https://gamineai.com/blog/pixel-art-combat-fx-hitstop-smear-frames-impact-timing-2026)).
- Freeze on contact: light 2 to 4, heavy 6 to 10, final 12 to 18 frames of 1/60 s; never the same for every hit (same page; fighting games go higher: [Sonic Hurricane](https://sonichurricane.com/?p=1043)). `fight2.SEG`

**Fight**
- Start at a disadvantage, use what lies around, show hit and reaction in one picture ([No Film School](https://nofilmschool.com/2014/12/jackie-chans-9-principles-action-comedy)).
- No weapon through a body: `python3 fight2.py check` must say ok.

**Wide shots (third person)** (28 Dec 2026; most pages below were read as search summaries only)
- Nobody stands on one flat line: near ones bigger and lower, far ones smaller and hazy, rocks close to the lens at the edges. `staging.View`, `boulders`, `near_rocks`
- One light for everything: a warm line on the sun's side and the figure's own long shadow on the ground. `staging.lay`
- Nobody is a statue: breath, weight, a step back and wide eyes when something big lands. `staging.alive`
- Giants start slowly and end fast, land with a small bounce and push a wave of dust ([Animation Mentor](https://www.animationmentor.com/?p=101320)).
- Long preparation, short blow, long aftermath; shake the camera along the blow ([Demon Slayer visual grammar](https://jbsiraudin.github.io/blog/demon-slayer-visual-grammar)). A shot of 1 to 2 s is enough.

**Through his own eyes (POV)**
- Use it for the one moment that must be felt, one second at most, then cut back outside. His own hands stay in the picture and do something ([Animation Mentor](https://www.animationmentor.com/blog/tutorial-animate-first-person-pov-shots/)).
- The blow pushes the view back and down, it does not spin it ([80.lv](https://80.lv/articles/breakdown-animating-a-first-person-battle-against-a-giant-warrior-bug)). One two-colour drawing on the contact, once per film.

**Weapons**
- It must be recognisable in solid black, and say who owns it ([Innovecs](https://www.innovecsgames.com/?p=26032)). `weapons.py`
- Start from a real object, then change one thing that belongs to the story (28 Dec 2026): Seris = a bishop's crosier whose dragon curls round an ember ([Walters](https://art.thewalters.org/object/44.25/)) with a monk's rings ([Met](https://metmuseum.org/art/collection/search/44892)); Dain's shield = planks and iron boss like the Gokstad shields ([Hurstwic](https://hurstwic.com/history/articles/manufacturing/text/viking_shields.htm)); the sword in the broom = the seven-branched sword, long taken for an odd halberd ([Isonokami shrine](https://www.mlit.go.jp/tagengo-db/en/R6-00143.html)). Aldric has the sun, Mirelle the moon.
- **Sevenfold**, the sword in the broom: seven branches, seven stars. One burned seal lights one star. It is a broom again right after the blow.

**The look since 28 Dec 2026** (code in `../sealed_1000/`: `hero.py`, `folk.py`, `golem.py`, `monsters.py`)
- Stocky bodies, big boots and hands, one big shape per person that is readable as a black silhouette. A dark line round every part; flat steps of shade (light, colour, shadow), no soft gradients.
- Something always moves: cloth on its own chain, breath, embers, a flame. Nobody is a statue.
- One thing on each figure shines, and only that. On a monster it is the place that must be hit.
- A held weapon never covers its owner's face, except for the moment of a wind-up.
- Every monster is one material plus one idea (a toad that lives in a bell, tea that woke up), and carries the sign of the seven branches where it fits.
- Close-ups: the large front-view faces (`party.aldric_face`, `dain_face`), not the small sprites enlarged.

**Characters**
- Each one a shape of their own, also in black: crown and gold shoulders, wide hat, hood with feather, veil, topknot with red scarf. Not one robe in five colours. `hero.WHO`, `party.KIT`
- Faces always: whites, iris, lids, brows, mouth, blinks; a mood for every moment (`cast.MOOD`, `opening.FEEL`). Nothing they hold may hide the face.
- A monster has an age and a heart: moss on everything that points up, vines, a tree, old signs, and a core the fight is about (fire opens the ribs, the arrow goes in). `golem.tools`

**Sound** (researched three times: 1 the basics, 2 the gaps, 3 looking for proof against our own rules)
- A hit = crack (first 50 ms, high) + body + weight (under 110 Hz) + tail ([Pixflow](https://pixflow.net/blog/sound-effects-layering), [Violet Recording](https://violetrecording.com/how-to-make-impact-sounds/)). **Three or four sounds per hit, no more** ([Boom Box Post](https://boombox-post.squarespace.com/blog/layering-sound-effects-how-and-why)).
- **What touches what decides the sound.** Steel on a broom is wood with a thin ring, not a sword clash; games record each pair of materials ([Assassin's Creed Shadows](https://www.asoundeffect.com/assassins-creed-shadows-game-audio/)).
- The crack sits on the contact frame, never earlier: people notice early sound from about 45 ms, late sound only from about 125 ms ([ITU-R BT.1359](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf)). Cut the run-in off a recording: `mixdown.snap`.
- Make room: drums and night step back 0.1 to 0.16 s before contact (our own number, no source gave one); before the biggest hit, silence ([Krotos](https://krotos.studio/blog/the-power-of-silence-times-when-less-was-more-in-sound-design)). So no automatic leveller at the end: it lifts the silence. `mixdown.master`
- No two swings or hits the same; a miss is only air. Change the pitch, but steel only a little ([Game Developer](https://gamedeveloper.com/audio/the-power-of-pitch-shifting)).
- Old kung fu films hit wood and whip cloth and towels ([Martial Tribes](https://martialtribes.com/?p=9298)): wood and cloth first, steel second.
- About -14 LUFS; YouTube turns louder films down ([Production Advice](https://productionadvice.co.uk/youtube-loudness/)).
- Real recordings, no breath, nothing shrill.
- Everything sounds where it is: left or right as in the picture, with the echo of the place. Giants = the same recording, slower ([Sound Ideas](https://sound-ideas.com/blogs/sound-ideas/the-sound-design-power-of-single-events-composed-of-multiple-closely)). 80 ms of near silence right before every blow. `sealed_1000/score.py`

**Music by scene** (`skills/fine-family-studio/assets/music`, credits beside it). Never two at once; change on a cut; put the piece's own big beat on the blow (`score.tune`)
| Scene | Piece |
|---|---|
| on the road, adventure | `adventure_woodland`, `adventure_sky` |
| a quiet evening, sad | `night_calm`, `sad_piano` |
| a wedding dance, 3/4 | `waltz_witches`: one bar = 1.800 s exactly, soft from bar 24, loud from bar 32; cut on the bar |
| a feast, merry | `feast_king` |
| mystery, something is wrong | `threat_drone`, `suspense` |
| a fight cut to a beat of .5 s | `battle_120`: 120 beats a minute, starts on a beat |
| a normal fight | `fight_commodus`, `fight_drums` |
| the boss appears, boss fight | `boss_descent`, `boss_loop`, `boss_battle` |
| victory, the hero of the song | `heroic_arcana`, `climax_anthem` |

**Secretly overpowered hero**
- The question is never "does he win" but "what does it cost, and what does he do with it" ([Rhyan Aneev ✔](https://rhyananeev.substack.com/p/writing-overpowered-protagonists)).
- One person nearly finds out (in our script: the child). The danger must be real, or hiding is only a pose. Both from blogs, no strong source.
- Each film its own shape; YouTube doesn't pay for mass-made, template stories ([YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en)).

## Added on 28 Dec 2026 (sample 5; code in `../sealed_1000`)
- **Characters** are painted in the director's sheet style, but our own: soft muted tones, one lighter patch up left, thin dark lines in the colour of the piece (never black), small quiet eyes, big hands and boots, piping on every hem. Paint each piece once, large, and move it on the skeleton. Never cut a piece out of a reference picture.
- **The Gatekeeper keeps his drawn look** and the close-up faces stay those of sample 3 (both chosen by the director).
- **Charge before a big blow**: plant the foot, load the hips, close the fist, light runs in, one look, then go. The force starts in the back foot; the fist is the last thing to leave. Cuts on the last blow: wide, fist, eyes, leap, into the lens, contact, wide again.
- **Named attacks**: the hero says the name, the big card comes with the first word, the last word lands on the blow. At most one name per person per fight. The quiet name is the strongest one: keep it for the hero.
- **Camera**: one smooth path per shot with a slow start and stop; a shake is a short pulse on contact, never a constant wobble. Before something huge appears the ground speaks first: three growing pulses, stones that jump, a low rumble cut into beats (phones cannot play a steady low tone).
- **Sound of the last blow**: the force climbs for two seconds, 80 ms of near silence, then the loudest hit of the film. The war horn is kept for that one moment.
- **Magic circles** say whose power it is and how far it has come: they grow ring by ring and lock with a click.
