# Fine Family Studio

A Claude Code skill: a pixel-animation studio for the Fine Family / Fine Print series.
Claude acts as the producer and the user as the director.

The skill is in `skills/fine-family-studio`:
- `SKILL.md`: the entry point.
- `references/master-prompt.md`: the full production rules.
- `assets/fine_family_pixel.html`: the pixel engine.
- `tools/`: capture, fight and audio scripts.

## Install
    git clone --depth 1 https://github.com/<owner>/fine-family-studio.git /tmp/ffs
    cp -R /tmp/ffs/skills/fine-family-studio ~/.claude/skills/
