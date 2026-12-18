# Voice Cast Sheet: "One Turn" (for approval)

Engine: **Piper TTS** (offline, free), voice set `en_US-libritts_r-medium`, trained on **LibriTTS-R (CC BY 4.0)**.
Not ElevenLabs. Every voice is synthetic. Credit line for the video description:
"Voices synthesized with Piper (rhasspy/piper, MIT) using the LibriTTS-R dataset (CC BY 4.0, Koizumi et al. 2023)."

Each character has a fixed speaker, pace and pitch (tools/vo.py `BIBLE`), so voices stay the same across all parts.

| Character | Speaker | Pace | Pitch | Extra processing | How it should read |
|---|---|---|---|---|---|
| Inspector Fine | 90 | slow (1.10) | 0 | none | Calm, dry baritone. Short sentences. Drops to a near-whisper before the CLICK. |
| Mina | 864 | brisk (0.95) | 0 | none | Warm mezzo, direct. Speeds up when she worries. |
| Pip | 60 | quick (0.90) | +3 st | none | **Synthetic kid voice** (an adult synthetic voice raised in pitch, not a real child's recording). Bursts of excitement. |
| Gramps Otto | 870 | slowest (1.22) | −1 st | low-pass + gentle tremor | Aged and kind. Long pauses. |
| Dot | 894 | quick (0.90) | 0 | none | Even and clipped; counts out loud. |
| Brick | 186 | slow (1.12) | −1 st | none | Deep and heavy; apologises while smashing things. |
| Sovereign Krell | 36 | measured (1.06) | −2 st | short metal-visor echo, high-pass | Calm menace and never shouts. Says "Citizens." |
| Narrator | 228 | normal | 0 | none | Warm female storyteller, separate from the family. |
| Mayor (NPC) | 822 | quick (0.92) | +1 st | none | Flustered and breathless. |

**Emotion tags** used in the Voice Script change pace, pitch, level and expressiveness:
neutral, happy, excited, sad, crying, angry, cold, scared, surprised, tender, determined, quiet, shout.

**Mix rules:** dialogue on its own bus; music and effects duck about 9 dB under lines (about 15 dB in fights) with 80 ms ramps; voice at least 6 dB above the bed; every line limited to −3 dBFS peak.

**Audition reel:** `voice_audition_reel.wav`, one signature line per character in the order of the table (narrator first, Krell twice).

**Known limits:** these are synthetic voices with stock prosody. Shouts and cries come out milder than an actor's would. Accents and names are read as written; odd words get respelled in the script (for example "Krell" is fine, but "Otto" may need "Ottoh").
