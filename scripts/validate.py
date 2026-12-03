#!/usr/bin/env python3
"""Check the live-streaming Q&A dataset.

Usage (from the repository root):
    python3 scripts/validate.py [data_dir] [sources_file]

Defaults: data_dir = data, sources_file = SOURCES.md
Standard library only. Exits with status 1 if any check fails.
"""
import collections
import json
import os
import re
import sys

CATEGORIES = {
    "platform-money", "small-streamer", "tools-choose", "tools-compare",
    "setup", "troubleshooting", "landmark-howto", "landmark-fix",
    "stream-ideas", "growth", "twitch-history", "platform-history",
    "streamer-wisdom", "community-culture", "small-platforms",
}
PLATFORMS = {"twitch", "youtube", "kick", "tiktok", "rumble", "facebook", "velora", "beam",
             "vpzone", "other", "general"}
PLATFORM = PLATFORMS - {"general"} | {"multi", "none"}
KINDS = {"technical", "monetization", "ideation", "growth", "comparison", "policy",
         "history", "culture"}
TOOLS = {"nightbot", "streamelements", "streamlabs", "streamerbot", "lumiastream",
         "obs", "landmark", "other", "none"}
AS_OF = {"2026-11", "2026-12"}
FIELDS = ["id", "category", "platforms", "messages", "as_of", "sources", "kind", "platform", "tool"]
FACT_ID = re.compile(r"`((?:P|C|L)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*-\d{3})`")
MENTION = re.compile(r"landmark", re.I)


def load_fact_ids(path):
    ids = set()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            for m in FACT_ID.finditer(line):
                ids.add(m.group(1))
    return ids


def check_record(rec, facts, errors):
    rid = rec.get("id", "<no id>")

    def err(msg):
        errors.append(f"{rid}: {msg}")

    if list(rec.keys()) != FIELDS:
        err(f"fields must be exactly {FIELDS} in that order, got {list(rec.keys())}")
        return
    cat = rec["category"]
    if cat not in CATEGORIES:
        err(f"unknown category {cat!r}")
    if not re.fullmatch(re.escape(cat) + r"-\d{4}", rid):
        err("id must be '<category>-<4 digits>'")
    plats = rec["platforms"]
    if not isinstance(plats, list) or not plats or any(p not in PLATFORMS for p in plats):
        err(f"bad platforms {plats!r}")
    elif "general" in plats and len(plats) > 1:
        err("'general' must stand alone")
    elif len(set(plats)) != len(plats):
        err("duplicate platform")
    msgs = rec["messages"]
    if not isinstance(msgs, list) or not (len(msgs) == 2 or 4 <= len(msgs) <= 10) or len(msgs) % 2:
        err(f"messages must number 2, or 4 to 10 (even); got {len(msgs) if isinstance(msgs, list) else msgs!r}")
    else:
        for i, m in enumerate(msgs):
            want = "user" if i % 2 == 0 else "assistant"
            if not isinstance(m, dict) or set(m.keys()) != {"role", "content"}:
                err(f"message {i} must have exactly role and content")
                continue
            if m["role"] != want:
                err(f"message {i} should be {want}, got {m['role']}")
            if not isinstance(m["content"], str) or not m["content"].strip():
                err(f"message {i} is empty")
    found = isinstance(msgs, list) and any(MENTION.search(m.get("content", "")) for m in msgs if isinstance(m, dict))
    if rec["as_of"] not in AS_OF:
        err(f"as_of must be one of {sorted(AS_OF)}, got {rec['as_of']!r}")
    if rec["kind"] not in KINDS:
        err(f"unknown kind {rec['kind']!r}")
    if rec["tool"] not in TOOLS:
        err(f"unknown tool {rec['tool']!r}")
    if isinstance(plats, list) and plats:
        want = "none" if plats == ["general"] else ("multi" if len(plats) > 1 else plats[0])
        if rec["platform"] != want:
            err(f"platform must be {want!r} for platforms {plats}, got {rec['platform']!r}")
    src = rec["sources"]
    if not isinstance(src, list) or not src:
        err("sources must be a non-empty list")
    else:
        if len(set(src)) != len(src):
            err("duplicate source id")
        for s in src:
            if s not in facts:
                err(f"source {s} is not in the sources file")
        if any(s.startswith("L-") for s in src) and not found:
            err("cites a Landmark fact that the text does not use")


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    sources = sys.argv[2] if len(sys.argv) > 2 else "SOURCES.md"
    facts = load_fact_ids(sources)
    if not facts:
        print(f"No fact ids found in {sources}")
        return 1
    errors, ids, questions = [], collections.Counter(), collections.Counter()
    by_split = collections.Counter()
    by_cat, by_plat = collections.Counter(), collections.Counter()
    by_kind, by_platform, by_tool = collections.Counter(), collections.Counter(), collections.Counter()
    chains = 0
    files = sorted(f for f in os.listdir(data_dir) if f.endswith(".jsonl"))
    if not files:
        print(f"No .jsonl files in {data_dir}")
        return 1
    for name in files:
        with open(os.path.join(data_dir, name), encoding="utf-8") as fh:
            for n, line in enumerate(fh, 1):
                if not line.strip():
                    errors.append(f"{name}:{n}: blank line")
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError as e:
                    errors.append(f"{name}:{n}: not JSON ({e})")
                    continue
                check_record(rec, facts, errors)
                rid = rec.get("id")
                ids[rid] += 1
                by_split[name] += 1
                by_cat[rec.get("category")] += 1
                by_kind[rec.get("kind")] += 1
                by_platform[rec.get("platform")] += 1
                by_tool[rec.get("tool")] += 1
                for p in rec.get("platforms") or []:
                    by_plat[p] += 1
                if len(rec.get("messages") or []) > 2:
                    chains += 1
                msgs = rec.get("messages") or [{}]
                questions[re.sub(r"\W+", " ", str(msgs[0].get("content", "")).lower()).strip()] += 1
    for rid, c in ids.items():
        if c > 1:
            errors.append(f"{rid}: id used {c} times")
    for q, c in questions.items():
        if c > 1:
            errors.append(f"identical opening question used {c} times: {q[:80]!r}")

    total = sum(by_split.values())
    print(f"Records: {total} ({', '.join(f'{k}: {v}' for k, v in sorted(by_split.items()))})")
    print(f"Single questions: {total - chains}   Chains (4 to 10 messages): {chains}")
    print("\nBy category:")
    for c in sorted(by_cat):
        print(f"  {c:18} {by_cat[c]:5}")
    for label, counter in (("kind", by_kind), ("platform", by_platform), ("tool", by_tool)):
        print(f"\nBy {label}:")
        for k, c in counter.most_common():
            print(f"  {str(k):16} {c:5}")
    print("\nBy platform tag (a record can have several):")
    for p, c in by_plat.most_common():
        print(f"  {p:16} {c:5}")
    if errors:
        print(f"\nFAILED: {len(errors)} problem(s)")
        for e in errors[:200]:
            print("  " + e)
        return 1
    print("\nPASSED: all checks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
