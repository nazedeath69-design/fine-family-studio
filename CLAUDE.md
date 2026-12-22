# Working on this repo
- After each finished round of work, commit and push to `main` on origin (no pull requests). Never commit `part1_full.mp4`, `part1_review_720p.mp4`, `episodes/one_turn/scenes/out/`, credentials or personal details.
- Latest status and what to check: `episodes/one_turn/OVERNIGHT_REPORT.md`. Studio rules: `skills/fine-family-studio/SKILL.md`.
- Swarm every task (director's standing request, 22 Dec 2026): split each task into independent parts and run them in parallel with several subagents (Agent tool), at least one of them checking the result. The lead gives each a clear brief and its own files, combines the work, verifies it and does the commit. Only a one-step answer or fix needs no swarm.
- Horror Shorts (`episodes/horror_shorts/`): Wren (he/him) is the main character of EVERY video. Draw him only from `cast/wren.py`; `python3 cast/lock.py <episode>` must pass before delivery. A redesign needs the director's yes, then `lock.py --relock`.
