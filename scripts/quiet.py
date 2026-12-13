r"""Run a command and print only what decides; the whole output goes to a log file, so nothing is lost.

usage: python -I quiet.py [--log FILE] [--tail N] [--max M] [--keep REGEX] -- CMD [ARGS...]

Printed (everything else stays in the log):
  - every line with a verdict word: FAIL, WARN, ERROR, Error, error:, Traceback, Exception, CHECK, or one that
    matches --keep REGEX (the first M of them, default 40, then how many more the log holds);
  - the last N lines (default 5): our scripts and ffmpeg put their verdict or their last error there;
  - the number of lines, the log path and the exit code. quiet.py exits with the command's own exit code.
The log defaults to quiet_<command>_<pid>.log in the system temp folder. When a printed line says something failed,
open the log around that line (grep -n, or Read with offset and limit), not the whole log.
Why: the output of python, ffmpeg and Blender was the largest context cost of our sessions that we could cut without
losing anything (a render or self-test log runs to hundreds of lines and decides on one). Quality guard: a line
with a verdict word is never hidden; selftest.py checks that on a 400-line run. See references/economy.md E3.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import collections
import os
import re
import subprocess
import sys
import tempfile

VERDICT = r"FAIL|WARN|ERROR|Error|error:|Traceback|Exception|\bCHECK\b"


def say(s):
    enc = sys.stdout.encoding or "utf-8"
    print(s.encode(enc, "replace").decode(enc), flush=True)


def main(argv):
    if "--" not in argv:
        raise SystemExit(__doc__)
    i = argv.index("--")
    opts, cmd = argv[:i], argv[i + 1:]
    if not cmd:
        raise SystemExit("no command after --")

    def opt(name, default):
        return opts[opts.index(name) + 1] if name in opts else default

    tail_n, max_m = int(opt("--tail", 5)), int(opt("--max", 40))
    pat = re.compile(VERDICT + ("|" + opt("--keep", "") if "--keep" in opts else ""))
    name = re.sub(r"[^A-Za-z0-9_.-]", "_", os.path.basename(cmd[0]))[:40]
    log = opt("--log", os.path.join(tempfile.gettempdir(), "quiet_%s_%d.log" % (name, os.getpid())))
    hits, tail, n, more = [], collections.deque(maxlen=tail_n), 0, 0
    with open(log, "wb") as f:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        for raw in p.stdout:
            f.write(raw)
            n += 1
            s = raw.decode("utf-8", "replace").rstrip("\r\n")
            if pat.search(s):
                if len(hits) < max_m:
                    hits.append((n, s))
                else:
                    more += 1
            tail.append((n, s))
        code = p.wait()
    shown = {k for k, _ in hits}
    for k, s in hits:
        say("%5d| %s" % (k, s))
    if more:
        say("      ... %d more verdict lines in the log" % more)
    for k, s in tail:
        if k not in shown:
            say("%5d: %s" % (k, s))
    say("[quiet] %d lines, exit %d, log %s" % (n, code, log))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
