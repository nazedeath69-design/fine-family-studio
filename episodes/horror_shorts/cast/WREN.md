# Wren: identity lock
He/him, about 19, the main character and the voice of every horror Short. Picture: `wren_sheet.png`.

**Never changes:** navy knit beanie with a crescent-moon pin on his right side (left of the picture) · messy black hair to the jaw · amber-brown eyes, light freckles · chunky cream-and-blue striped scarf · dark headphones with red rings round his neck · rust-red parka, cream fur-lined hood worn down, cream cuffs · blue jeans, square red patch with white stitches on his left knee (right of the picture) · cream sneakers · green backpack.

**Voice:** `hor` in `skills/fine-family-studio/tools/vo.py` (am_michael 70 / am_liam 30, speed 0.95, pitch -0.5). He tells every story in the first person: dry, tired, trying not to sound scared. From Whistler Part 2 on the same voice acts every line with `cast/act.py` (reference: `wren_voice.wav`).

**May change:** pose, expression, light, wetness or dirt that the story explains. A new pose goes INTO `wren.py`, built from the same pieces, never into an episode folder. Seen from the side with his whole body he moves on his skeleton, `body.py`, painted from the same pieces.

**Every episode:** he is on screen in the first 10 seconds, he narrates, and `python3 cast/lock.py <episode>` passes. The Passenger, the Counter and Bus 13 belong to story 1 and come back only when a story needs them.
