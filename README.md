# Тіло всемогутньої істоти (Body of an Almighty Being)

A living Claude Code skill: the whole craft of physically accurate space CGI videos in one body (Blender 5.x from
Python, numpy compositing, ffmpeg, our own sound and local TTS narration; YouTube Shorts and long videos). Each
organ is a job: brain (facts, story), eyes (look-dev), hands (renders), skin (finish, encode), voice (sound),
immune system (checks, troubleshooting). Every rule says how it was learned and whether it has been tested in a
real render, mix or video. It is updated after every lesson, and nothing learned is ever deleted.

Install: `git clone https://github.com/u9415920279-pixel/tilo-vsemohutnoi-istoty ~/.claude/skills/tilo-vsemohutnoi-istoty`
(the folder name must equal the skill's `name`). The skill and this repository were called `space-cgi-artist` up to
version 1.2.1; the old address redirects here.

Layout:
- `SKILL.md` - the core that loads every time: the body map, the workflow, the top tested rules, an index.
- `references/*.md` - the lessons by topic, read only when a job needs them; `troubleshoot.md` (symptom, cause,
  fix) and `commands.md` (tested commands) are the two to open first when something is wrong.
- `scripts/` - the check tools. `python -I scripts/selftest.py` runs them all on synthetic inputs (needs numpy,
  Pillow and an ffmpeg build with libvmaf for the banding check) and ends with `scripts/skill_lint.py`.
- `assets/plan-template/` - working plan files of a voiceless Short.
- `evals/` - five test cases with their graders.
