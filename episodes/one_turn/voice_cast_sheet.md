# Voice Cast Sheet v2: "One Turn" (more human, with emotion)

Engine: **Kokoro** (82M, Apache-2.0, offline; the local backend of the **characteristic-voice** skill). Not ElevenLabs.
Every voice is synthetic. Credit for the description: "Voices: Kokoro TTS (hexgrad/Kokoro-82M, Apache-2.0). Breaths: Freesound CC0 (otherthings, EverydayEldritch.com)."

What changed from v1 (Piper): a more natural voice model; performance marks in the script (fillers, held beats, cut-offs, real breaths); emotions now also change pause length, add a tremble (sad, crying, scared) and add a breath before the line (determined, shout, sad: a breath; scared, surprised: a gasp; tired: a sigh).

| Character | Kokoro voice (blend) | Pace | Pitch | Extra | How it should read |
|---|---|---|---|---|---|
| Inspector Fine | am_onyx 60 + am_michael 40 | 0.92 | 0 | none | Low, dry and economical. Short words; breathes before big lines. |
| Mina | af_heart | 1.00 | 0 | none | Warm, direct; anger comes out fast. |
| Pip | am_puck 50 + af_sky 50 | 1.06 | +4 st | none | **Synthetic kid voice**: an adult voice blend raised in pitch, not a real child's recording. Bursts of "Oh!" |
| Gramps Otto | bm_daniel | 0.93 | −1 st | low-pass, slight tremor | Slow and kind; starts with "Hmm." |
| Dot | bf_emma | 1.06 | 0 | none | Crisp British; counts. |
| Brick | am_fenrir | 0.92 | −1 st | none | Deep; "Oh— sorry." |
| Sovereign Krell | bm_george 70 + am_onyx 30 | 0.95 | −2 st | visor echo, high-pass | Never hurries. "Hm." before he decides. |
| Narrator | bf_isabella | 0.96 | 0 | none | Warm British storyteller. |
| Mayor | am_santa | 1.08 | +1 st | none | Flustered and gasping. |
| Clerk | am_echo | 1.04 | +1 st | none | Rattled. |
| Guard | am_eric | 1.00 | −1 st | none | By the book, then a tired sigh. |
| Chef | am_adam | 0.96 | 0 | none | Easy and warm. |
| Young Gramps | bm_daniel-style blend (bm_lewis 50 + bm_fable 50) | 0.92 | 0 | soft memory echo | Gentle, from far away. |

**Emotion tags:** neutral, happy, amused, excited, sad, crying, angry, cold, scared, surprised, tender, determined, quiet, shout, tired.
**Performance marks:** `...` held beat · `—` cut off mid-word · `[breath]` `[gasp]` `[sigh]` real breath recordings · fillers hmm/oh/heh/uh, 2–4 per line at most.
**Mix rules (unchanged):** dialogue bus; bed ducks about 9 dB (about 15 dB in fights) with 80 ms ramps; voice at least 6 dB above the bed; every line peaks at −2.7 dBFS or lower.
**Limits:** synthetic voices; crying is a tremble plus breaths, not real sobbing; laughs are spoken ("heh"), not real laughter.
