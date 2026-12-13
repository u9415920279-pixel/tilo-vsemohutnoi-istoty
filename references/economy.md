# Economy: spending the usage limit without losing quality (the metabolism)

Read when: before starting helper agents or a workflow; at the start of a long session or a big job; when the
limit is low; when command output or images begin to flood the conversation.
The law of this file: save only where nothing that decides is lost. Every saving below either keeps the same
information (on disk, in a log, one command away) or replaces an expensive way with a cheaper one that does the
same check. What must never be cut is in E8.
Sections:
- E1 What costs what (MEASURED on our sessions)
- E2 Helper agents and workflows: when they pay for themselves
- E3 Output: print only what decides
- E4 Reading: the section, not the file
- E5 Pictures: one sheet, not a pile of frames
- E6 Writing and editing
- E7 The session itself: turns, length, handoffs
- E8 Never save on these (the quality guard)
- E9 Tools tried and not used

## E1 What costs what (MEASURED)
Counted with `scripts/agent_cost.py` on our transcripts, 2026-12-12/13. These are token counts, a like-for-like
size of a job, not a bill (how much a cache read weighs on the limit against fresh input is not measured here).
- Every turn re-sends the whole context. One long working session (434 turns, 507 tool calls) added up to 119 M
  input tokens, 274 k a turn on average; its context started at 129 k (instructions, tools, memory, skill list)
  and peaked at 371 k. So one extra turn late in a session costs about the whole context again, and anything that
  enters the conversation is paid again on every later turn until the conversation is compacted.
- A helper agent starts at 76 k (an Agent-tool helper of the general type) to 100-110 k (a workflow agent) before
  it has read anything. A blind grader that read one 20 KB file and answered: 2 turns, 171 k input in all. Doing
  that read in the main thread adds only the file and the answer (about 6-15 k).
- The same skill test drive (same prompt, same files): 4-6 turns cost 0.48-0.80 M input; 12-14 turns cost
  1.36-1.58 M. The difference was batching: the cheaper runs sent several reads in one turn.
- Helpers told to read all the audit reports peaked at 306-343 k context each, ran the account into the 5-hour limit
  and changed nothing (4 agents, 19.8 M input). The same job with one filtered worklist each (17-40 KB) peaked at
  206-257 k and finished in about 20 minutes (12-12).
- A 9-agent research workflow (12-11) died at the limit with nothing usable. On 12-06, 87 agents took about 66 % of
  a day's usage, and the instructions re-read every turn (hundreds of unrelated plugins) about 10 %.
- What entered the long session above: 474 tool results, 1.27 M characters in all (median 1.1 k, largest 26 k), and
  44 images. Estimated at 4 characters a token and 750 pixels a token, the text was about 0.3 M tokens and the
  images about 0.1 M: command output, not pictures, was the bigger stream.

## E2 Helper agents and workflows: when they pay for themselves
- Do it in the main thread when the job is a handful of tool calls, a lookup whose target is known, a number to
  compute (a direct Python calculation, not a physics agent) or a check a script already does. TESTED: the 12-11
  and 12-12 workflows that broke this rule ran into the 5-hour limit with nothing usable; the 12-12 job then
  finished with filtered inputs (E1).
- An agent pays when it adds something the main thread cannot: an independent, blind reading (graders, an
  adversarial check), or truly parallel work too big for one context. Then:
  - Brief it with ONE filtered input: only its files and its findings, 17-40 KB, and the words "do not open the
    full reports". An agent that must read a lot before it writes dies before it writes (E1).
  - Keep the count under 10 and the scope narrow; one owner per file; freeze a copy of any check script it runs.
  - Tell it to send independent reads in one turn and to return a short structured answer (JSON with named
    keys), not a narrative. Its turns multiply its 76-110 k start.
  - Give it only the tools it needs (a grader needs Read, nothing else). TO TEST: whether a narrower agent type
    starts smaller than 76 k.
  - Its report is a claim: check it against the files before building on it (a diff, `skill_lint.py --against`).
- Never read an agent's whole transcript into the conversation (hundreds of KB). Pull the one field you need with a
  short script, or measure it with `scripts/agent_cost.py DIR`.
- Before a fleet, say what it will cost (agents x ~0.5-1.5 M input each, from E1) and whether the limit has room.

## E3 Output: print only what decides
- Run long or noisy commands through `scripts/quiet.py -- CMD ...`: it prints every line with a verdict word
  (FAIL, WARN, ERROR, Traceback, CHECK ...), the last 5 lines and the exit code, and keeps the whole output in a
  log. Nothing is lost: when a printed line says something failed, open the log around that line. TESTED
  2026-12-13: the self-test's 37 lines came back as 9, with its one FAIL line kept.
- Shorter forms for one-off commands: `| tail -3` when the verdict is the last line (our checks end with
  "N/N passed" or "0 FAIL, 0 WARN"); `| grep -E "FAIL|WARN|Error"`; ffmpeg with `-v error`; ffprobe with
  `-show_entries` for just the fields you need.
- Write big results to a file (JSON, CSV) and print a one-line summary of it; read the file only for the part a
  decision needs.
- Long background jobs: log to a file; check progress by the last line or by the count of finished chunks, not by
  printing the log. A job is alive when its CPU seconds grow, not merely because its process exists (2026-12-13:
  a starved comp had 107 CPU seconds in 74 minutes and no chunk).

## E4 Reading: the section, not the file
- Open only the reference file the workflow step names, and inside it the section: grep the heading or the
  keyword, then read with an offset and a limit. Each topic file starts with its list of sections for this reason.
- A script's manual is its docstring: `python -I scripts/<name>.py --help`. Read the source only to change it or
  when the docstring does not answer.
- Check a fact in a file with grep (one line) before reading the file; read a big file in parts.
- Do not re-read a file you just wrote or edited to "verify" it: the tool would have failed if the write failed.
- Read a whole file when the job is the whole file (an audit, a rewrite): skimming it then costs quality.

## E5 Pictures: one sheet, not a pile of frames
- Look at a video through its contact sheet (the eyes skill's LOOK AT sheets: one image with the first seconds,
  one with the whole) rather than many single frames; open a full frame only where the sheet shows a question.
- A still checked for one detail: crop or zoom to that region, at the scale the question needs.
- A file rewritten without new content (a chapter re-joined from chunks already looked at) is not new: note that it
  was seen and why, and look at the chunks that really are new. Every new picture is still looked at (E8).

## E6 Writing and editing
- Change a file with targeted replacements, not by writing the whole file again: a rewrite pays the whole file in
  output tokens and risks dropping lines. For many edits across files, one anchored patch script (each anchor must
  match exactly once, or nothing is written) does them in one turn.
- Keep replies short: what was done, the numbers that prove it, what is open. No recap of what the reader saw.
- Generate repetitive text (tables, lists of commands) with a script from data, not by hand.

## E7 The session itself: turns, length, handoffs
- Batch: send independent tool calls together in one message, and chain dependent shell steps in one command.
  Every turn saved is a whole context saved (E1).
- A fresh session for each big job: the context starts near 129 k and a long session passes 300 k, so the same
  turn costs two to three times more late in a long session. End a big job with a handoff file (what is done,
  what runs, the next steps, the paths) so the next session starts from it, not from a re-read of everything.
- Keep the enabled plugins and connectors to the ones the work uses: their instructions are re-read every turn
  (about 10 % of a day's usage on 12-06).
- Plan the expensive steps for when the limit has room; do the cheap, independent chores while a render runs.

## E8 Never save on these (the quality guard)
These checks cost little next to what they prevent (a re-render costs hours, a re-upload costs a day's slot):
- the facts: every number on screen computed or cited (references/facts.md 6);
- eyes on every new image and video, and reading their sheets before any judgement or the next render step;
- the checks on the ENCODED file: av_check, loudness, colour tags, captions true at every moment;
- `selftest.py` and `skill_lint.py --against` before every commit of this skill;
- a blind grader when the question is "is the new version better" (the one place where a helper adds quality).
If saving and a check disagree, the check wins.

## E9 Tools tried and not used
TESTED 2026-12-12, each in isolation, without changing the Claude Code setup:
- rtk and context-mode compress command output, but dropped what we needed (a render log reduced to "0 errors",
  file lists without dates) and add hooks that clash with the eyes hook. `scripts/quiet.py` keeps the verdict
  lines and the whole log instead.
- jcodemunch needs a paid licence for a monetized channel; serena forbids the built-in Read and Edit; caveman's
  command line sends telemetry by default.
A general compressor cannot know which line of our output decides, so it either keeps too much or drops a verdict.
