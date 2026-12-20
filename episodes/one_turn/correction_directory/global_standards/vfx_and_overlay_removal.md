# VFX and overlays

- **"Stair-step cyan bars"** (FIXED): these are the light stairs Krell walks down from the sky crack (sc05) and back up (sc19).
  They were drawn in front of the cast for the whole scene, so they cut across faces. They're now in front only while someone is
  walking on them (so the shoes sit into the steps), and behind the cast the rest of the time. Engine: `stairWalk()` in the page,
  `window.STAIRWALK` in fight_cap.
- **"HUD line graph"** (FIXED): this is Krell's cracked visor projecting his dying world (a city skyline and the crack across its
  sky) in sc19. It hung at head height across Fine's face; it now projects up into the rain above everyone's heads.
- **Flat striped beam** (FIXED): the fused fire + gravity beam (sc17, sc18) was hard 4 px orange/violet blocks. It's now two strands
  braiding round a white-hot core with a soft glow; when it bends around Fine each stream keeps its element colour with a travelling pulse.
- **Brown circular smoke stamps** (FIXED): these are the breaches where Krell's bolts punch through brick (sc05, sc07, sc09, sc17).
  The blast removed a perfect circle of bricks, so the hole read as a flat octagon. The edge is now ragged (each brick has its own
  break radius) and the bricks round the hole are scorched with soot.
- **Camera brackets** (BY DESIGN): Mina's camera viewfinder (`VIEWFINDER`, sc05). She photographs Krell and sees his visor flicker.
