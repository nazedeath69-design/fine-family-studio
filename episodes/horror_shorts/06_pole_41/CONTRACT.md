# Never Hang Up First, Part 3: Pole 41. Story and build contract
Pixel horror Short, 1080x1920, 30 fps, about 57 s. The votes said HOLD ON (director, 26 Dec 2026). Follows the hook plan (`../brand/CHANNEL.md` section 4) and `../../horror_long/02_the_operator/SHORTS_OUTLINE.md`. Must work for somebody who has seen nothing.
**Question** (on screen by second 1): SO WHERE IS SHE NOW? **Progress:** POLE 38, 39, 40, ??, 41. **Stake:** he may not hang up, or he loses her; it ends only when the child hangs up first. **Answer:** she has been at pole 41 all along, and didn't know. **Last beat:** the box goes dark, another phone rings with his voice on it, somebody whistles.

## Shots (function(t, T), t in seconds, any T; T below is an estimate)
| shot | file | T | line | picture |
|---|---|---|---|---|
| call | dial.py | 2.0 | WREN: She calls me every night. | FRAME 1 STOPS THE THUMB: an old phone dial, huge, where a face should be, black hair round it, holes lit amber one after another, already moving; his hand with the receiver at the left. As the film's `dialop.c10_amber`, tall |
| where | self.py | 1.9 | So where is she now? | his face at the receiver in the box, she stands behind the glass; he doesn't see her |
| walk | woods.py | 3.4 | As long as I don't hang up, I can find her. | the woods from the side: he walks along the wire, receiver at his ear, trees slide past; a pole with the tin plate 38 comes through the picture, big enough to read. Far behind, one trunk too many |
| prints | woods.py | 3.7 | Footprints. One shoe. One bare foot. | wet ground from straight above, the trail running UP the picture; on "shoe" (share SHOE) and "bare" (share BARE) water flashes up in that print, so the eye finds it; his hand comes down beside the bare one, half as long |
| ear | self.py | 1.7 | PHONE: Is she there? | close, walking: he looks at the receiver |
| child | self.py | 2.2 | She hung up on a child once. | long ago, warm: a small yellow raincoat from behind in the phone box, rain |
| search | woods.py | 2.1 | She's still looking for her. | between the trunks something very tall and narrow walks from right to left past a pole with the plate 39, a weak amber light at its head, which turns from side to side. Never fast |
| follow | woods.py | 3.8 | Something walked when I walked. It stopped when I stopped. | he walks towards us or from the side, plate 40 in the picture; the tall one behind him steps when he steps. On share STOP both stand still. He doesn't turn round. It is clearly nearer than in search |
| gone | woods.py | 2.4 | Then the next pole was gone. | the hollow: in the film deep black water (`gap.hollow`), now drained: mud, roots, a last puddle. Plate 40 on the left bank, 42 on the far one, the fallen pole between them; the wire goes down into the mud. He stands small at the edge |
| note | dial.py | 4.6 | In the mud, there was a note. / EDITH: Gone to fetch her. Back soon. | his hands hold a wet, torn page (from the log): "Gone to fetch her. / Back soon. / E. Crane" in neat pencil. He wipes mud off on share WIPE; readable from then on |
| shoe | dial.py | 2.4 | And under it, her other shoe. | straight down between roots: his hand clears leaves (share CLEAR) off a neat old black strap shoe, the RIGHT one, its small brass buckle glints |
| behind | self.py | 1.6 | PHONE: Is she there? | his face close, he has frozen; behind him a grey pleated skirt fills the picture |
| feet | woods.py | 3.6 | It was right behind me. One shoe. One bare foot. | low, at the ground: his sneakers in front, and behind them her grey hem comes down; a wet black shoe with a buckle on share SHOE, a long bare grey foot on share BARE |
| plate | dial.py | 2.0 | Pole forty-one. | his hand wipes mud from a tin plate on the broken stump: 41 (share SEEN) |
| dial | dial.py | 5.4 | She's been here all along. And nobody ever told her. / CHILD: You came. | the dial bent down to him, dark, tilted a little like somebody who listens; his hand holds the receiver up to it. On share CAME (the child's words) all holes light up, amber, one after another, quickly |
| edith | dial.py | 3.0 | EDITH: I'm sorry I was so long, love. | where the dial was, a young woman's face (film: `edith.py`), warm, in the fog, a neat bun, she speaks (`mouth(t)` is given by make.py, see below), eyes wet but calm |
| shoes | dial.py | 2.0 | CHILD: Bye, Edith. | both black shoes stand side by side on the moss, neatly, nobody in them; warm light and fog above them drift away |
| down | self.py | 2.5 | This time, the little girl hung up first. | he takes the receiver from his ear at last |
| dark, ring, listen | self.py | 7 | PHONE: Don't hang up. + the whistle | the box on the road goes dark; far up the road another red light comes on, a phone rings; he looks up |

## Must hold
- Wren only from `cast/wren.py`, never redesigned. He holds the receiver with his right hand (left in the picture) at his ear all the time until `down`; he does everything else with the other hand. Mouth shut (he tells the story as a voice-over).
- **Never a body, bones, a wound or blood.** Her left foot wears the shoe, the right one is bare; the shoe in the mud is the right one. In the film the torn card is gone from the box wall by now.
- No camera shake, no quick zoom, no flashes. Something in the picture moves all the time; a new event at least every 3 s. Not too dark: it has to read on a phone in daylight; large shapes.
- Quiet zones: captions y 296 to 340 in close shots, y 356 to 398 in wide ones (`walk search follow gone`): calm there in the middle 200 px. HUD top left x 8 to 116, y 8 to 40. Nothing important right of x 230 below y 216.
- Not told: why she hung up on the child (only the film tells), what becomes of the child.

## Rules for art
First line of a module: `import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d] + [os.path.join(_d, p) for p in ('../05_hold_on', '../04_never_hang_up', '..', '../cast', '../01_never_wait_alone', '../02_now_there_are_two')]`, then `from engine.px import *`. Film pictures come through `../04_never_hang_up/film_art.py` (`art(module, painter, ...)`: read its header; the film's own LAYER painters on a 480x480 canvas, 270 columns cut out). Wrap and reuse, never edit or copy another file's functions. A shot returns (480, 270, 3) uint8, under 80 ms a frame after the first; no state between frames (frames are drawn in 4 processes, in any order). Shares (SHOE = .4 and so on) are module constants 0..1 of T: make.py moves them onto the words. Layers with random texture: fixed seeds.

## Changed after a stranger watched it (final cut, 57.6 s)
- New shot `bye`: the child in the raincoat hangs up herself on "the little girl hung up first" (it was unclear who that is).
- The whistle is heard once far off at pole 40 (caption `[ WHISTLING ]`), so the last question is not out of nowhere. The video ends on the third note.
- The plate holds until "all along", the far box stands on the road, the click is a real recording (`small_hangup.mp3` is a voice saying "hang up": do not use it as a sound).
