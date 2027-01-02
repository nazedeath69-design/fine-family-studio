# Every improvement the director asked for
Director, 1 Jan 2027: "Each improve you must remember so it can be applied to the future video as well." So: read this before drawing, and check a section against it before sending. After every answer of the director add the new point here, in the same commit. Details live in the lists named at the end.

## Story and pace
- Show more than is said: more action, less talk, fast cuts. One whole film, shown section by section so changes come early.
- The feeling must be earned and seen (betrayal, hatred, grief), and the face fits the moment: nobody smiles by default.
- A morning or joke that comes back is never the same twice.
- Something only we have in every film: our matte print look, our own monsters and weapons. Copy a style, never a character.
- A hero who climbs meets several foes, each clearly stronger than the last, and each in a **different place** (market, roofs, snow, fire, garden, hill), never the same arena again and again (director, 1 Jan).
## People
- Different heights, widths, muscles, helmets, shields. Recognisable as black shapes, also in a group.
- No pointed chins. The close-up face style stays as it was approved. Women grown-up, dressed, modest.
- The person looks right in the far view too, not only close up.
## Body and fight
- Weight, coil before the blow, twist, dodge, follow-through, a charged last punch with a close-up. A team fights as a team.
- Knees bend the right way; toes never point down; no foot, cape or weapon goes through the ground or a body. Nobody is cut off at the edge.
- Capes, hair and scarves move like real cloth, after the body.
- Ground breaks, craters and rubble fall with real weight; the ground trembles when something huge comes.
- Camera smooth. Different hit effects, not the same one again; the cracked screen once per film.
## Picture
- No gloss, no lines or swirls as decoration over the picture, no digital glitch. Going back in time = ink and paper.
- Smoke is solid, without holes of sky, and softens away as a whole.
- Nothing floats: boots, swords and lids are held, thrown or lying. Loose boots are tied as a pair.
- Dark contact shadow under every foot and body. Sunbeams, dust and a veil of air in every big place.
- Things that land touch what they land on: a pair of boots comes down soles first and stands in its hollow. Figures and animals standing side by side do not cross each other; only one thing may stand in front of another, and never at its feet.
- A crooked sword has ONE clear kink and the same shape in every shot; soft waves read as a blade that melts. From the moment somebody holds a weapon it is drawn as part of the hand (`hold=`), never laid over the picture.
- After a flight or a roll the camera goes along: he comes to rest well inside the frame.
- Seen from our own sheets: an arm raised behind a head reads as long hair; a round mark must be a circle, not an oval; cracks are straight and jagged, never wavy.
- **Blood and gore are wanted** (director, 1 Jan, replaces the old "no gore"): sprays, drops that fly and land, puddles, cuts and soaked clothes that stay until the bell, a splash on the picture before the cut. Hard edges, our four reds (`died_999/gore9.py`); the monster has dark violet instead of blood. Nobody is taken apart, no child is hurt. Check in every close-up that the wound is still there, and in every new morning that it is gone.
- Attack names made of the attack itself, never like a strip stuck on.
- Titles readable: no flame over a letter, still for 1.2 to 1.8 seconds. The word that matters turns gold when said.
## Sound
- Real songs and catchy fight music, another piece for every fight. Music 30 %, everything else 70 %; the music steps back for effects and words.
- Real recordings for effects, each with its credit. Nothing shrill, no gasps.
- Voices like real people, with the feeling of that second: quiet ones near, loud ones rough, never flat, never the same twice. Main hero goofy, the woman who cares for him warm and motherly.
- Silence just before the greatest stroke. A voice never covers a great stroke: the cut waits for the word.
- A training montage: each idea once, 2 to 2.5 seconds, about 45 seconds together, no second scene that says the same. Cut whole bars out of the song where it repeats itself.
- **Prove the music:** after mixing, compare the finished sound with the song file and see that the chosen place really plays (film 2, check 1, played the intro instead of the chorus and nobody noticed).
- Do not work on a voice after the recording: no roughness, no dulling filter. It sounds in the film as it did in the sample the director chose.
- Voices that sound made ruin everything else (director, 1 Jan, "it sounds so bad"): before a film is recorded, two lines per person in different voices go to the director, who chooses.
## Work
- Free and allowed only (CC0, CC BY, OFL), names in the description. No credits spent without a yes.
- **The director checks a film only three times** (1 Jan), each time at most 4 minutes of new film. So cut a film into three parts, check everything ourselves in between, put the points of one check into all that follows, and show part three inside the whole corrected film. For film 2: 1 = sections 1 to 3, 2 = sections 4 to 6, 3 = sections 7 and 8 and the whole film.

The lists: `STYLE_2D_LIST.md` (picture), `VOICE_LIST.md`, `PRODUCTION_LIST.md` (before it goes out), `RULES.md` (fights, weapons, music), `STYLE_3D_LIST.md` (only if we ever go 3D).
- **No black longer than half a second inside a film** (director, 1 Jan): people think it is over. Let the sound of the next scene start before its picture. Dust is soft and has the colour of the ground, no curls in it.
- **Hits and many arms** (director's list, 1 Jan 2027): steel on steel stands still for two pictures (`stop` in `died_999/part3.py`); of four arms only the one that strikes is bright; a blade that makes sparks on the ground must touch the ground; dust is low, soft and in layers, never round balls; people in the stands differ in size, hats and flags; feet stay in the picture.
- **Memes of the day belong in the film** (director, 1 Jan 2027): three to five per film, each short (1 to 4 s), done by our own characters, and the story goes on without a word about them. Film 2 has the sideways "Randy" dance, 6-7, our own bird in the snow with a "2027" sign, and aura points (`died_999/memes9.py`). A meme's song only with its maker's yes: credit alone is no licence and YouTube can take the money of the whole film.
- **Thumbnails** (director, 2 Jan 2027): anime, never a real human face, and nothing that looks made by AI: one hero in the middle, close, glowing eyes, crisp lines, a ruined arch round him, flying stones and sparks, the enemy small in the distance. No invented letters, no halo, no lamps or parts that mean nothing; hands checked. The words are ours, 2 or 3, and cover no face.
- **Darker style, seen on our own sheets** (2 Jan 2027, `died_999/dark9.py`, not judged yet): one glowing colour per fighter; glow in an eye needs a slit, fine rays and one white light, or it looks like fruit; a bright disc behind a figure stays below white before the bloom; round dust balls with dark cores read as skulls, so dust is soft; a run needs the passing pose between the two long steps; the big one never stands still while the other one lands: he draws the next blow.
