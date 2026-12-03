#!/usr/bin/env python3
"""Draw the dataset card's charts from the data.

Usage (from the repository root):
    python3 scripts/make_charts.py [data_dir] [out_dir]

Defaults: data_dir = data, out_dir = assets. Needs matplotlib (pip install matplotlib).
Writes five PNG files: kinds.png, platforms.png, tools.png, kind_by_category.png,
kind_by_tool.png. Every number is counted from the records, so re-running after
an edit keeps the charts in step with the data.
"""
import collections
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Validated categorical order (blue, orange, aqua, yellow, magenta, green, violet, red).
KIND_ORDER = ["technical", "comparison", "monetization", "ideation", "growth", "policy", "history", "culture"]
KIND_LABEL = {
    "technical": "Technical",
    "comparison": "Comparison",
    "monetization": "Monetization",
    "ideation": "Ideation",
    "growth": "Growth and advice",
    "policy": "Platform rules",
    "history": "History and lore",
    "culture": "Community culture",
}
KIND_COLOR = {
    "technical": "#257de0",
    "comparison": "#f47230",
    "monetization": "#00b894",
    "ideation": "#f2a600",
    "growth": "#ee7fac",
    "policy": "#008a17",
    "history": "#6a4ce2",
    "culture": "#ec4647",
}
PLATFORM_LABEL = {
    "twitch": "Twitch", "youtube": "YouTube", "kick": "Kick", "tiktok": "TikTok",
    "rumble": "Rumble", "facebook": "Facebook", "velora": "Velora", "beam": "BEAM",
    "vpzone": "VPZONE", "other": "Other platforms", "multi": "Several platforms",
    "none": "Not platform-specific",
}
TOOL_LABEL = {
    "nightbot": "Nightbot", "streamelements": "StreamElements", "streamlabs": "Streamlabs",
    "streamerbot": "Streamer.bot", "lumiastream": "Lumia Stream", "obs": "OBS Studio",
    "landmark": "Landmark", "other": "Other tools", "none": "No specific tool",
}
CATEGORY_LABEL = {
    "setup": "Setup", "troubleshooting": "Troubleshooting", "tools-choose": "Choosing a tool",
    "tools-compare": "Comparing tools", "platform-money": "Platform money and rules",
    "small-streamer": "Small streamers", "stream-ideas": "Stream ideas", "growth": "Growing a channel",
    "landmark-howto": "Landmark how-to", "landmark-fix": "Landmark fixes",
    "twitch-history": "Twitch history and lore", "platform-history": "Other platforms' history",
    "streamer-wisdom": "Advice from streamers", "community-culture": "Community culture",
    "small-platforms": "Newer platforms",
}
# Rows that are buckets, not named items, go last whatever their size.
TAIL = {"other", "none", "multi"}

INK = "#191919"
INK_2 = "#666666"
GRID = "#e6e6e6"
SURFACE = "#ffffff"
BAR = "#257de0"

plt.rcParams.update({
    "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 11,
    "text.color": INK,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK_2,
    "xtick.color": INK_2,
    "ytick.color": INK,
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
})


def load(data_dir):
    recs = []
    for name in sorted(os.listdir(data_dir)):
        if name.endswith(".jsonl"):
            with open(os.path.join(data_dir, name), encoding="utf-8") as fh:
                recs.extend(json.loads(line) for line in fh if line.strip())
    return recs


def ordered(counter, labels):
    named = sorted((k for k in counter if k not in TAIL), key=lambda k: -counter[k])
    tail = [k for k in labels if k in TAIL and k in counter]
    return named + tail


def title(fig, text, sub):
    fig.text(0.03, 0.965, text, fontsize=16, fontweight="bold", va="top", color=INK)
    fig.text(0.03, 0.905, sub, fontsize=11, va="top", color=INK_2)


def style_axes(ax):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="y", length=0, pad=8)
    ax.tick_params(axis="x", length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=1)
    ax.set_axisbelow(True)


def donut(recs, out):
    c = collections.Counter(r["kind"] for r in recs)
    keys = [k for k in KIND_ORDER if c[k]]
    total = sum(c.values())
    fig = plt.figure(figsize=(10, 6.2), dpi=150)
    title(fig, "What the questions are about", f"{total:,} conversations by kind of question")
    ax = fig.add_axes([0.02, 0.04, 0.55, 0.8])
    ax.pie([c[k] for k in keys], colors=[KIND_COLOR[k] for k in keys], startangle=90,
           counterclock=False, wedgeprops={"width": 0.36, "edgecolor": SURFACE, "linewidth": 2})
    ax.text(0, 0.06, f"{total:,}", ha="center", va="center", fontsize=26, fontweight="bold")
    ax.text(0, -0.16, "conversations", ha="center", va="center", fontsize=11, color=INK_2)
    ax.set_aspect("equal")
    lx = fig.add_axes([0.6, 0.1, 0.38, 0.72])
    lx.axis("off")
    n = len(keys)
    for i, k in enumerate(keys):
        y = 1 - (i + 0.5) / n
        lx.add_patch(plt.Rectangle((0, y - 0.035), 0.06, 0.07, color=KIND_COLOR[k], transform=lx.transAxes))
        lx.text(0.1, y, KIND_LABEL[k], va="center", fontsize=13, transform=lx.transAxes)
        lx.text(1.0, y, f"{c[k]:,}  ({100 * c[k] / total:.0f}%)", va="center", ha="right",
                fontsize=13, color=INK_2, transform=lx.transAxes)
    fig.savefig(out)
    plt.close(fig)


def ranked_bars(recs, field, labels, out, heading, sub):
    c = collections.Counter(r[field] for r in recs)
    keys = ordered(c, labels)
    fig = plt.figure(figsize=(10, 0.5 * len(keys) + 1.9), dpi=150)
    title(fig, heading, sub)
    top = 1 - 1.35 / (0.5 * len(keys) + 1.9)
    ax = fig.add_axes([0.26, 0.06, 0.66, top - 0.06])
    ys = list(range(len(keys)))[::-1]
    ax.barh(ys, [c[k] for k in keys], height=0.56, color=BAR)
    ax.set_yticks(ys, [labels[k] for k in keys], fontsize=12)
    mx = max(c.values())
    for y, k in zip(ys, keys):
        ax.text(c[k] + mx * 0.012, y, f"{c[k]:,}", va="center", fontsize=11, color=INK)
    ax.set_xlim(0, mx * 1.1)
    style_axes(ax)
    fig.savefig(out)
    plt.close(fig)


def stacked(recs, field, labels, out, heading, sub, order=None):
    by = collections.defaultdict(collections.Counter)
    for r in recs:
        by[r[field]][r["kind"]] += 1
    totals = collections.Counter({k: sum(v.values()) for k, v in by.items()})
    keys = order or ordered(totals, labels)
    keys = [k for k in keys if totals[k]]
    kinds = [k for k in KIND_ORDER if any(by[x][k] for x in keys)]
    # legend under the subtitle, in rows of up to four
    rows = [kinds[i:i + 4] for i in range(0, len(kinds), 4)]
    leg = 0.36 * len(rows)
    h = 0.52 * len(keys) + 2.1 + leg
    fig = plt.figure(figsize=(11, h), dpi=150)
    title(fig, heading, sub)
    for n, row in enumerate(rows):
        lx = fig.add_axes([0.03, 1 - (1.45 + 0.36 * n) / h, 0.94, 0.3 / h])
        lx.axis("off")
        for i, k in enumerate(row):
            x = i * 0.25
            lx.add_patch(plt.Rectangle((x, 0.2), 0.016, 0.6, color=KIND_COLOR[k], transform=lx.transAxes))
            lx.text(x + 0.022, 0.5, KIND_LABEL[k], va="center", fontsize=11, transform=lx.transAxes)
    ax = fig.add_axes([0.24, 0.05, 0.68, 1 - (1.45 + leg) / h - 0.05])
    ys = list(range(len(keys)))[::-1]
    left = [0] * len(keys)
    for k in kinds:
        vals = [by[x][k] for x in keys]
        ax.barh(ys, vals, left=left, height=0.58, color=KIND_COLOR[k], edgecolor=SURFACE, linewidth=1.5)
        left = [a + b for a, b in zip(left, vals)]
    ax.set_yticks(ys, [labels[k] for k in keys], fontsize=12)
    mx = max(left)
    for y, t in zip(ys, left):
        ax.text(t + mx * 0.012, y, f"{t:,}", va="center", fontsize=11, color=INK)
    ax.set_xlim(0, mx * 1.1)
    style_axes(ax)
    fig.savefig(out)
    plt.close(fig)


def main():
    data_dir = sys.argv[1] if len(sys.argv) > 1 else "data"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "assets"
    os.makedirs(out_dir, exist_ok=True)
    recs = load(data_dir)
    n = len(recs)
    donut(recs, os.path.join(out_dir, "kinds.png"))
    ranked_bars(recs, "platform", PLATFORM_LABEL, os.path.join(out_dir, "platforms.png"),
                "Conversations by streaming platform",
                f"{n:,} conversations; \"Several platforms\" means the question spans more than one")
    ranked_bars(recs, "tool", TOOL_LABEL, os.path.join(out_dir, "tools.png"),
                "Conversations by streaming tool",
                "The tool each conversation is mainly about")
    cat_order = ["setup", "troubleshooting", "tools-choose", "tools-compare", "platform-money",
                 "small-streamer", "stream-ideas", "growth", "streamer-wisdom", "twitch-history",
                 "platform-history", "small-platforms", "community-culture", "landmark-howto",
                 "landmark-fix"]
    stacked(recs, "category", CATEGORY_LABEL, os.path.join(out_dir, "kind_by_category.png"),
            "Kinds of question in each category",
            "What kind of question each category holds",
            order=cat_order)
    stacked(recs, "tool", TOOL_LABEL, os.path.join(out_dir, "kind_by_tool.png"),
            "Kinds of question for each tool",
            "How-to and fixes, choosing, money and ideas, per tool")
    print(f"Wrote 5 charts for {n} records to {out_dir}/")


if __name__ == "__main__":
    main()
