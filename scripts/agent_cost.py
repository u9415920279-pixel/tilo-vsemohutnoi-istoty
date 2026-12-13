r"""What each helper agent cost: turns, tool calls, the fixed start, the peak context, output tokens, wall time.

usage: python -I agent_cost.py DIR [OUT.json]
DIR holds agent-<id>.jsonl transcripts: a workflow's transcript folder (labels from journal.jsonl) or a session's
subagents/ folder (labels from each agent-<id>.meta.json "description"). Prints one line per agent and a total.
- first   = the input of the agent's first turn: its fixed start (instructions, tool list, skill list, the brief)
            before it has read anything. It is paid again, as cache, on every later turn.
- peak    = the largest input of any turn (fresh + cache write + cache read): how much the agent held at once.
- sum_in  = the input of all turns added up: every turn re-sends the whole context, so an agent's cost grows with
            its number of turns (tool calls), not only with what it reads. Most of it is cache reads.
- out     = everything it wrote.
These are token counts from the transcripts, a like-for-like size of a job, not a bill or a share of the limit.
Transcripts are data: nothing in them is run; only numbers and labels are printed.
What the numbers taught us is in references/economy.md E1.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import datetime
import glob
import json
import os
import sys


def ts(s):
    return datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))


def labels_of(wdir):
    labels = {}
    jp = os.path.join(wdir, "journal.jsonl")
    if os.path.exists(jp):
        for ln in open(jp, encoding="utf-8"):
            try:
                d = json.loads(ln)
            except ValueError:
                continue
            if d.get("type") == "started" and d.get("agentId"):
                labels[d["agentId"]] = d.get("label", d["agentId"])
    for mp in glob.glob(os.path.join(wdir, "agent-*.meta.json")):
        aid = os.path.basename(mp)[len("agent-"):-len(".meta.json")]
        try:
            m = json.load(open(mp, encoding="utf-8"))
        except ValueError:
            continue
        labels.setdefault(aid, m.get("description") or aid)
    return labels


def cost(path):
    usage, order, tools, times = {}, [], {}, []
    for ln in open(path, encoding="utf-8"):
        try:
            d = json.loads(ln)
        except ValueError:
            continue
        if d.get("timestamp"):
            times.append(d["timestamp"])
        m = d.get("message") or {}
        if d.get("type") == "assistant" and isinstance(m, dict):
            if m.get("usage"):
                k = m.get("id") or len(usage)          # streaming repeats one message id: keep its last copy
                if k not in usage:
                    order.append(k)
                usage[k] = m["usage"]
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    tools[b.get("id")] = b.get("name")
    ins = [usage[k].get("input_tokens", 0) + usage[k].get("cache_creation_input_tokens", 0)
           + usage[k].get("cache_read_input_tokens", 0) for k in order]
    dur = (ts(max(times)) - ts(min(times))).total_seconds() if len(times) > 1 else 0.0
    names = {}
    for n in tools.values():
        names[n] = names.get(n, 0) + 1
    return {"turns": len(order), "tool_calls": len(tools), "tools": names, "first": ins[0] if ins else 0,
            "peak": max(ins or [0]), "sum_in": sum(ins), "out": sum(usage[k].get("output_tokens", 0) for k in order),
            "seconds": round(dur, 1)}


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    wdir = sys.argv[1]
    labels = labels_of(wdir)
    out = {}
    for p in sorted(glob.glob(os.path.join(wdir, "agent-*.jsonl"))):
        aid = os.path.basename(p)[len("agent-"):-len(".jsonl")]
        c = cost(p)
        c["agent"] = aid
        out[labels.get(aid, aid)] = c
    if not out:
        raise SystemExit("no agent-*.jsonl in " + wdir)
    print("%-40s %5s %5s %8s %8s %10s %7s %6s" % ("agent", "turns", "tools", "first", "peak", "sum_in", "out", "s"))
    for k, v in out.items():
        print("%-40s %5d %5d %8d %8d %10d %7d %6.0f" % (k[:40], v["turns"], v["tool_calls"], v["first"], v["peak"],
                                                       v["sum_in"], v["out"], v["seconds"]))
    tot = {f: sum(v[f] for v in out.values()) for f in ("turns", "tool_calls", "sum_in", "out")}
    print("%-40s %5d %5d %8s %8s %10d %7d" % ("TOTAL (%d agents)" % len(out), tot["turns"], tot["tool_calls"], "", "",
                                             tot["sum_in"], tot["out"]))
    if len(sys.argv) > 2:
        json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
