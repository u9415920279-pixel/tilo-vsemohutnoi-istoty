# space-cgi-artist

A living Claude Code skill: craft notes for physically accurate space CGI videos (Blender 5.x from Python,
numpy compositing, local TTS narration, YouTube Shorts and long videos). Each rule says how it was learned and
whether it has been tested in a real render or video. It is updated after every lesson.

Install: copy this folder to `~/.claude/skills/space-cgi-artist/`.

Layout: `SKILL.md` is a short core (workflow, top tested rules, index) that loads every time; the lessons live in
`references/*.md` by topic and are read only when a job needs them; `scripts/` holds the tested tools
(`python -I scripts/selftest.py` checks them all on synthetic inputs; needs numpy, Pillow and ffmpeg).
