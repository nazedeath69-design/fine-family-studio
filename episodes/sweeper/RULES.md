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

**Weapons**
- It must be recognisable in solid black, and say who owns it ([Innovecs](https://www.innovecsgames.com/?p=26032)). `weapons.py`

**Sound** (researched three times: 1 the basics, 2 the gaps, 3 looking for proof against our own rules)
- A hit = crack (first 50 ms, high) + body + weight (under 110 Hz) + tail ([Pixflow](https://pixflow.net/blog/sound-effects-layering), [Violet Recording](https://violetrecording.com/how-to-make-impact-sounds/)). **Three or four sounds per hit, no more** ([Boom Box Post](https://boombox-post.squarespace.com/blog/layering-sound-effects-how-and-why)).
- **What touches what decides the sound.** Steel on a broom is wood with a thin ring, not a sword clash; games record each pair of materials ([Assassin's Creed Shadows](https://www.asoundeffect.com/assassins-creed-shadows-game-audio/)).
- The crack sits on the contact frame, never earlier: people notice early sound from about 45 ms, late sound only from about 125 ms ([ITU-R BT.1359](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf)). Cut the run-in off a recording: `mixdown.snap`.
- Make room: drums and night step back 0.1 to 0.16 s before contact (our own number, no source gave one); before the biggest hit, silence ([Krotos](https://krotos.studio/blog/the-power-of-silence-times-when-less-was-more-in-sound-design)). So no automatic leveller at the end: it lifts the silence. `mixdown.master`
- No two swings or hits the same; a miss is only air. Change the pitch, but steel only a little ([Game Developer](https://gamedeveloper.com/audio/the-power-of-pitch-shifting)).
- Old kung fu films hit wood and whip cloth and towels ([Martial Tribes](https://martialtribes.com/?p=9298)): wood and cloth first, steel second.
- About -14 LUFS; YouTube turns louder films down ([Production Advice](https://productionadvice.co.uk/youtube-loudness/)).
- Real recordings, no breath, nothing shrill.

**Secretly overpowered hero**
- The question is never "does he win" but "what does it cost, and what does he do with it" ([Rhyan Aneev ✔](https://rhyananeev.substack.com/p/writing-overpowered-protagonists)).
- One person nearly finds out (in our script: the child). The danger must be real, or hiding is only a pose. Both from blogs, no strong source.
- Each film its own shape; YouTube doesn't pay for mass-made, template stories ([YouTube Help](https://support.google.com/youtube/answer/1311392?hl=en)).
