# Voice list: how every line is spoken
Our working version of the director's "Voice-Over Performance & Emotional Delivery Directory" (1 Jan 2027). Use it with `PRODUCTION_LIST.md` for every spoken line of this channel.
**Kept from before:** no audible gasps, sighs or sobs and nothing shrill (director, 28 Dec). Fear and grief are shown with pauses, a tremble, a falling pitch or a swallowed word. The director can lift this.

## 1. Before recording: each line in `lines*.json` gets
| Field | What |
|---|---|
| `energy` | 1 to 10. Neighbouring lines of one scene differ by 2 or more, unless the calm is meant |
| `feels` | what they feel, against what they say ("she is worried and hides it behind a smile") |
| `soft`, `full` | the two readings: held back, and everything |
| `say` | what is really spoken; `...` is a short pause, `. ` a longer one; one stressed word in the direction |
| `pause` | longest silence kept: 0.3 s small beat, 0.5 to 0.7 s thought, 1.2 s only before a reveal |

## 2. What to write in a direction
| Wanted | Words that work |
|---|---|
| Warm / cold | low chest voice, a smile in every word / flat, no smile, every word the same height |
| Held-back grief | tight throat, very quiet, holding it back, slower on the last words |
| Rage | low and slow first; one sharp word; never a long scream |
| Fragile | very quiet, the voice trembles on the last word, close to tears but holding it |
| Deadpan | dry, no melody at all |
| Turn in mid-sentence | name the word where it turns ("starts cheerful, drops low and flat on the last word") |
| Finality / doubt | the pitch falls at the end / goes up and hangs in the air |
| Shout into whisper | two lines, two takes, joined; never one direction for both |
| False calm | energy 2 before the line with energy 9 |
| Exhausted | low creaky voice, slow, breaks a little on the first word |
| Cut off | stop in the word; the next sound comes in less than 0.1 s |

## 3. Who is who (one voice, one rhythm each)
| | Voice | Rhythm |
|---|---|---|
| Tobin | young, chest voice, goofy | quick, stops before the joke, the joke itself dry |
| Elin | low, warm, motherly | lively in the morning, very slow when it matters |
| Corvin | very deep, nearly a whisper | one word at a time, long silence round it |
| Garrick | bright, show-off, over-articulated | stretches the vowels |

**Film 2, chosen by the director 1 Jan 2027:** voice A for both. Everybody speaks with Chatterbox (`died_999/speak_a.py`) from VCTK speakers: Tobin p226, Elin p267, Corvin p254, sweeper p281. VCTK is CC BY 4.0, name it in the description.
**Changed by the director the same evening:** ElevenLabs (`eleven_v4`), Tobin = Josh, Elin = Sarah; the lines with feeling tags are `xi` in `died_999/lines*.json`. Breaths and a small laugh are allowed again (their correction list), still nothing shrill.

## 4. Choosing the take
Record both readings, three seeds each (`TAKE=soft|full SEEDS="1 2 3" python3 speak9.py takes <folder>`). Throw out wrong words, gasps, flat takes (range under 2 semitones, unless deadpan), and takes far from the person's own pitch. Comedy and quiet scenes take `soft` when in doubt, danger takes `full`. Nobody here can hear: the director's ear decides.

## 5. Mixing
| Scene | Sound of the voice |
|---|---|
| Intimate, whisper, thought | dry and near, almost no room |
| Normal | a little of the room one sees |
| Shout, arena, void | more room, less bass |
The voice itself is left alone (director, check 1 of film 2): no filter against s-sounds, no added warmth, no roughness. Music stays behind the words (30 / 70 rule).
