#!/usr/bin/env python3
"""How a project's agent opens outside pages: by browser, how many, how many refused.

Reads Claude Code's transcripts on this machine, changes nothing. A refusal is told by the page title or the
tool's error, so a refusal with an ordinary title is missed: read the listed hosts, not the share alone.
  browser-use.py <project folder suffix> <since YYYY-MM-DD> [<until YYYY-MM-DD>] [--own <host>]...
"""
import collections, datetime, glob, json, os, re, sys
from urllib.parse import urlparse

args = sys.argv[1:]
own = {"127.0.0.1", "localhost", ""}
while "--own" in args:
    i = args.index("--own"); own.add(args[i + 1]); del args[i:i + 2]
suffix, since = args[0], args[1]
until = args[2] if len(args) > 2 else "9999"
start = datetime.datetime.fromisoformat(since).timestamp()
TOOLS = {"mcp__claude-in-chrome__navigate": "chrome", "mcp__playwright__browser_navigate": "playwright", "WebFetch": "webfetch"}
BATCH = "mcp__claude-in-chrome__browser_batch"
KEYS = tuple(k.encode() for k in (*TOOLS, BATCH))
REFUSED = re.compile(r"\b403\b|forbidden|access denied|just a moment|attention required|captcha|are you (a )?human|"
                     r"verify you are|pardon our interruption|request blocked|security check|net::ERR|chrome-error://", re.I)


def site(url):
    return (urlparse(str(url or "")).hostname or "").removeprefix("www.")


opened, refused, seen = collections.Counter(), collections.defaultdict(collections.Counter), set()
files = [f for d in glob.glob(os.path.expanduser(f"~/.claude/projects/*{suffix}"))
         for f in glob.glob(d + "/**/*.jsonl", recursive=True) if os.path.getmtime(f) >= start]
for f in files:
    calls = {}
    with open(f, "rb") as fh:
        for line in fh:
            ids = calls and b'"tool_result"' in line and any(c.encode() in line for c in calls)
            if not ids and not (b'"tool_use"' in line and any(k in line for k in KEYS)):
                continue
            try:
                j = json.loads(line)
            except ValueError:
                continue
            content = (j.get("message") or {}).get("content")
            for b in content if isinstance(content, list) else []:
                if b.get("type") == "tool_use" and b.get("name") == BATCH and since <= j.get("timestamp", "")[:10] <= until:
                    if b["id"] in seen:
                        continue
                    seen.add(b["id"]); calls[b["id"]] = ("chrome", BATCH)
                    acts = b["input"].get("actions")
                    for a in acts if isinstance(acts, list) else []:
                        if isinstance(a, dict) and a.get("name") == "navigate" and site(a.get("input", {}).get("url")) not in own:
                            opened["chrome"] += 1
                elif b.get("type") == "tool_use" and b.get("name") in TOOLS and since <= j.get("timestamp", "")[:10] <= until:
                    host = site(b["input"].get("url"))
                    if host not in own and b["id"] not in seen:
                        seen.add(b["id"]); calls[b["id"]] = (TOOLS[b["name"]], host)
                        opened[TOOLS[b["name"]]] += 1
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in calls:
                    kind, host = calls.pop(b["tool_use_id"])
                    text = json.dumps(b.get("content"), ensure_ascii=False)
                    if host == BATCH:  # each page read in a batch names its title and address
                        for t, u in set(re.findall(r"Title: ([^\\]*)\\nURL: ([^\\\s]+)", text)):
                            if REFUSED.search(t) and site(u) not in own:
                                refused[kind][site(u)] += 1
                        continue
                    title = re.search(r"Page Title: ([^\\]*)", text)
                    if REFUSED.search(title.group(1) if title else text[:600]):
                        refused[kind][host] += 1
print(f"{suffix}, {since}..{until if until != '9999' else 'now'}: {len(files)} transcripts")
for kind in ("chrome", "playwright", "webfetch"):
    n, r = opened[kind], sum(refused[kind].values())
    print(f"{kind:10} opened {n:4}  refused {r:3}" + (f" ({r / n:.0%})  {dict(refused[kind].most_common(12))}" if r else ""))
