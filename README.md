# StreamerQA: live streaming help for Twitch, Kick, YouTube and TikTok

Niche understanding of Twitch, Kick, Rumble and other streaming platforms: 2,369 English question-and-answer conversations about running a live stream and the culture around it. They cover OBS and encoder settings, chatbots and alerts (Nightbot, StreamElements, Streamlabs, Streamer.bot, Lumia Stream and others), earning money on each platform, platform rules, growing a small channel, and stream ideas such as subathons, charity streams and holiday streams. They also cover multistreaming (Restream, Streamlabs, SE.Live and each platform's rules), IRL streaming gear (BELABOX on Orange Pi, LiveU, Teradek, backpacks, bonding and SRT), smart lights and plugs, Twitch's history and lore, the history of other platforms (Mixer, DLive, Parti, Trovo, Kick, YouTube Gaming, Facebook Gaming, Rumble and more), newer platforms such as Velora, BEAM and VPZONE, community culture (emotes, r/LivestreamFail, chat habits and trolling eras), and advice from well-known streamers in their own words.

The questions are modelled on what streamers really ask in public forums, support communities and help pages, written the way they type (lowercase, typos, half-sentences). The answers are direct, specific and dated. Every answer rests on a list of sourced facts, and every record names the facts it uses, so any claim can be checked against its source.

## What is inside

![Conversations by kind of question](assets/kinds.png)

Every conversation has one **kind**: what sort of question it is.

| Kind | What the question is about | Records |
|---|---|---|
| `technical` | Setting up and fixing things: OBS, encoders, bitrate, browser sources, alerts, bot commands, timers | 852 |
| `comparison` | Which tool to use, or one tool against another | 412 |
| `monetization` | Earning: subs, tips, fees, payouts, tax forms | 366 |
| `ideation` | What to stream: events, subathons, streamathons, holiday and charity streams | 87 |
| `policy` | Platform rules: eligibility, terms, music and copyright, giveaways, gambling | 63 |
| `history` | Twitch's history and lore, and the history of other platforms | 324 |
| `growth` | Growing an audience and a community, and advice from well-known streamers | 171 |
| `culture` | Community culture: emotes, chat habits, r/LivestreamFail, trolling eras, raids | 94 |

![Conversations by streaming platform](assets/platforms.png)

Every conversation has one **platform**: the platform the question is about, `multi` when it spans several, or `none` when it is not tied to one (an OBS setting, a stream idea, a piece of general advice). The `platforms` list keeps every platform involved: Twitch 905, YouTube 376, Kick 322, TikTok 181, Rumble 126, Facebook 40, Velora 12, VPZONE 11, BEAM 7, other platforms 104, not platform-specific 776.

![Conversations by streaming tool](assets/tools.png)

Every conversation has one **tool**: the tool it is mainly about. For a question that names a tool, that tool; for "X or Y", the first one named; for a question that names none, the tool the answer settles on, or `none` when the answer needs no tool. Tools outside the named set (Fossabot, Moobot, Ko-fi, Throne, Crowd Control, TikFinity, Restream, StreamYard, Tiltify and others) are counted as `other`.

![Kinds of question in each category](assets/kind_by_category.png)

![Kinds of question for each tool](assets/kind_by_tool.png)

### Categories

| Category | What the questions are about | Records | Chains |
|---|---|---|---|
| `setup` | Setting up streams and tools: OBS, encoders, bitrate, browser sources, chatbots, commands, timers, alerts, multistreaming, IRL encoders, smart lights and plugs, going live on each platform | 413 | 96 |
| `troubleshooting` | Fixing problems: dropped frames, black captures, alerts not showing or silent, bots not replying, timers not posting | 223 | 40 |
| `tools-choose` | Which tool to use for a job: alerts, chatbots, text to speech, tips, smart lights, viewer interaction | 257 | 84 |
| `tools-compare` | Two or more named tools compared (StreamElements vs Streamlabs, Nightbot vs StreamElements, NVENC vs x264...) | 153 | 33 |
| `platform-money` | How each platform pays: eligibility, revenue splits, payouts, tax forms, rules that affect earnings | 153 | 11 |
| `small-streamer` | Earning and getting started with a small audience: what to set up first, tips, memberships, realistic expectations | 195 | 52 |
| `stream-ideas` | What to stream: holiday and Christmas streams, subathons, streamathons, charity streams, community game nights, events | 92 | 21 |
| `growth` | Growing a channel: schedules, raids, collabs, clips, tags and titles, keeping chat engaged | 64 | 7 |
| `streamer-wisdom` | Advice from well-known streamers (Ludwig, Mizkif, Pokimane, CohhCarnage, Disguised Toast, Day9 and others), quoted from the source or paraphrased with credit, plus the practical takeaway | 132 | 26 |
| `twitch-history` | Twitch's history and lore: Justin.tv, the Amazon purchase, Twitch Plays Pokémon, TwitchCon, records, policy changes, its own emotes | 143 | 26 |
| `platform-history` | Other platforms' history: YouTube Live and YouTube Gaming, Mixer and Beam, Facebook Gaming, Kick, TikTok LIVE, Rumble, Trovo, DLive, Parti and others | 173 | 29 |
| `small-platforms` | Newer and smaller platforms: Velora, BEAM, VPZONE, the Global Livestreaming Alliance, ANTISLAVE | 28 | 2 |
| `community-culture` | Community culture: emotes and where they come from, BTTV/FFZ/7TV, r/LivestreamFail, chat habits, trolling eras and hate raids | 110 | 22 |
| `landmark-howto` | Questions about Landmark (landmark.stream) by name: what it does and how to set it up | 184 | 46 |
| `landmark-fix` | Fixing problems in Landmark | 49 | 13 |
| **Total** | | **2,369** | **508** |

- **Single questions:** 1,861 records with one question and one answer.
- **Chains:** 508 conversations of 4 to 8 messages in which the asker's follow-ups narrow down what they need. Some end at a tool, some at a platform's own feature, and some at "you don't need a tool for this".
- **Splits:** `train` (2,250 records) and `validation` (119 records), about 95/5, stratified by category. Each record is one whole conversation, so no conversation is split across the two files.
- **Answer length:** median 65 words per answer.

## Record format

One JSON object per line:

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `<category>-<number>`, unique |
| `category` | string | one of the fifteen categories above |
| `platforms` | list of strings | `twitch`, `youtube`, `kick`, `tiktok`, `rumble`, `facebook`, `velora`, `beam`, `vpzone`, `other`, or `general` alone when no platform is involved |
| `messages` | list | alternating `user` and `assistant` turns, starting with `user`; 2 messages for a single question, 4 to 8 for a chain |
| `as_of` | string | the month the facts were read: `2026-11` or `2026-12` |
| `sources` | list of strings | ids of the facts the answer relies on, listed in `SOURCES.md` |
| `kind` | string | `technical`, `comparison`, `monetization`, `ideation`, `policy`, `growth`, `history` or `culture` |
| `platform` | string | `twitch`, `youtube`, `kick`, `tiktok`, `rumble`, `facebook`, `velora`, `beam`, `vpzone`, `other`, `multi` or `none`; always matches `platforms` |
| `tool` | string | `nightbot`, `streamelements`, `streamlabs`, `streamerbot`, `lumiastream`, `obs`, `landmark`, `other` or `none` |

These values are fixed. New releases add records, not new values, unless the card says so in the changelog.

### Example: a single question

```json
{
  "id": "troubleshooting-0075",
  "category": "troubleshooting",
  "platforms": ["youtube"],
  "messages": [
    {"role": "user", "content": "nightbot timers dont post on youtube when i test before going live"},
    {"role": "assistant", "content": "Expected. On YouTube, Nightbot only joins your chat while the stream is live and public, so before you go live there's no Nightbot in chat to post them. Test after the stream starts, on a public stream, and remember each timer still needs its Chat Lines minimum in the last 5 minutes before it posts."}
  ],
  "as_of": "2026-12",
  "sources": ["C-nightbot-002", "C-nightbot-016"],
  "kind": "technical",
  "platform": "youtube",
  "tool": "nightbot"
}
```

### Example: a chain

`troubleshooting-0146` (OBS, not platform-specific):

> **User:** obs bottom bar shows dropped frames in red. is my pc too weak?
>
> **Assistant:** No, that one isn't your PC. OBS says dropped frames mean the connection to the streaming server is unstable, or can't keep up with the bitrate you set, so OBS had to throw frames away. It calls OBS itself an extremely unlikely cause.
>
> PC problems show up as rendering lag or encoding lag in View, Stats. Dropped frames are network. Start by lowering your bitrate; OBS suggests 75% of your total upload speed as a starting point.
>
> **User:** ok so what bitrate then. upload is 10mbps
>
> **Assistant:** Following OBS's 75% starting point, about 7,500 kbps total, but your platform's own limits come first. On Twitch, the 1080p60 guideline is 6,000 kbps and Twitch says to stay under 80% of steady upload, so 6,000 fits. On Kick, its help advises staying under half your upload, so about 5,000 kbps. Test at the hour you normally stream.

## Loading it

```python
import json
rows = [json.loads(line) for line in open("data/train.jsonl", encoding="utf-8")]
tech = [r for r in rows if r["kind"] == "technical" and r["tool"] in ("streamerbot", "obs")]
```

With the Hugging Face `datasets` library: `load_dataset("LandmarkStream/StreamerQA")` from the Hub, or `load_dataset("json", data_files={"train": "data/train.jsonl", "validation": "data/validation.jsonl"})` from a copy of this repository.

The `messages` field is in the chat format most fine-tuning libraries take directly.

## Intended use

- Fine-tuning or evaluating assistants that answer live streamers' questions: OBS and encoder settings, chatbots, alerts, platform money and rules, stream ideas.
- Retrieval: the answers are short and each cites its facts, so they work as a knowledge base with checkable sources.
- Testing whether a model gives dated, specific answers instead of generic advice.
- Teaching an assistant the history, lore and culture of live streaming, so it can explain an emote, a famous moment or a platform's past correctly.

Not suited for: legal or tax advice, current prices without checking the source, or any language but English.

## How it was made

1. **Facts first.** Facts were compiled from official sources and read on a stated date: Twitch, YouTube, Kick, TikTok, Rumble and Meta help centres, blogs and terms; the documentation, help and pricing pages of the tools streamers use (Nightbot, StreamElements, Streamlabs, Streamer.bot, Lumia Stream, OBS Studio, Fossabot, Moobot, Ko-fi, Throne, Fourthwall, Crowd Control, TikFinity, Tiltify, Restream, StreamYard and others); and Landmark's public documentation. Each fact has its source URL and read date.
2. **Questions from real patterns.** The December 2026 additions paraphrase the kinds of questions people post on public forums (the OBS forums, the Nightbot and Streamer.bot communities, StreamElements and Streamlabs support communities, Lumia's forum) and in official FAQs. `SOURCES.md` lists the URL each question pattern came from. No post was copied and no username or personal detail was used.
3. **Drafting.** Answers were drafted with the help of a language model, using only those facts, and cite the fact ids they use. Prices and rules carry their date.
4. **History, culture and advice.** The second December update drew its facts from official announcements and blogs, major news outlets, and Wikipedia articles together with the sources they cite. Streamers' advice was taken from interviews, talks, articles and their own posts; a quote is used only where the exact words appear in the linked source, and archived copies are linked where the original is paywalled.
5. **Checks.** Separate passes checked facts against their official pages again and checked every record for accuracy, fairness to the products named, tone and duplication. Facts that could not be confirmed were removed with the records that depended on them. A validation script (`scripts/validate.py`) checks the format, the category values, that every source id exists and that ids and opening questions are unique.

## Sources

`SOURCES.md` lists every fact the answers rely on (2,034 facts), with its id, wording, source URL, the date it was read and how many records cite it. Pages that only render with JavaScript (Twitch's help centre, some TikTok, YouTube and Streamlabs pages) were read from a search engine's extract of the official page, and the file says so for each one. It ends with the question-pattern URLs.

## Limits

- **Dated.** Facts were read in November and December 2026. Prices, revenue shares, payout thresholds, eligibility rules and feature lists change, sometimes monthly. Check the source before relying on a figure.
- **Synthetic conversations.** The questions resemble real streamers' questions and follow public question patterns; they are not real users' messages, and no personal data is included.
- **Coverage is uneven.** Twitch and OBS have the most records; Facebook and the newer platforms have the fewest. Console streaming, VTuber software and music licensing are thin.
- **People and quotes.** Quotes from streamers appear in quotation marks only where the exact words were found in the linked source; everything else is a paraphrase with credit. Some quotes come from an outlet's write-up of a stream rather than the stream itself, and `SOURCES.md` says which. Living people are described neutrally; allegations are not included unless a question asks, and then only with their outcome.
- **Hateful material is described, never reproduced.** Records about trolling eras and hate raids explain what happened without repeating slurs or spam.
- **General technique advice.** Some setup and troubleshooting answers give general practice (filter order, testing upload speed, audio routing) that is not tied to a single cited fact.
- **Not professional advice.** Answers about tax, age rules, gambling rules and contracts summarise what the platforms say; they are not legal or tax advice.
- **English only.**

## Changelog

- **2026-12 (third update):** 373 new conversations (2,369 in all) and 230 new facts: deeper history of Mixer and Beam, DLive, Parti, Facebook Gaming and Trovo; multistreaming with Restream, Streamlabs Multistream, SE.Live, OBS plugins and each platform's simulcast rules; IRL streaming gear (BELABOX on Orange Pi and Rock boards, LiveU, Teradek, backpacks, UnlimitedIRL kits, phone encoders, SRT and SRTLA); smart lights and plugs; more money and stream-idea questions. 36 existing conversations and 6 facts were corrected where products changed (SE.Live now has a Mac beta, Restream's free-plan branding, Kick multistreaming now Partner-only, Landmark multi-chat is for reading).
- **2026-12 (second update):** 559 new conversations (1,996 in all) and 675 new facts. New categories `streamer-wisdom`, `twitch-history`, `platform-history`, `small-platforms` and `community-culture`. New kinds `history` and `culture`; `growth` now also holds advice. New platform values `velora`, `beam`, `vpzone` and `other`. 53 more Rumble conversations in `setup`, `platform-money`, `troubleshooting` and `small-streamer`.
- **2026-12:** 577 new conversations (1,437 in all). New categories `stream-ideas` and `growth`. New fields `kind`, `platform` and `tool` on every record. More coverage of Nightbot, StreamElements, Streamlabs, Streamer.bot, Lumia Stream, OBS and encoders, and holiday, subathon and growth questions. Facts that changed since November were corrected and their records updated.
- **2026-11:** first version, 860 conversations.

## Citation

```bibtex
@misc{streamerqa_2026,
  title        = {StreamerQA: live streaming help for Twitch, Kick, YouTube and TikTok},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://github.com/LandmarkStream/StreamerQA}},
  note         = {Version 2026-12, CC0 1.0}
}
```

Hugging Face: https://huggingface.co/datasets/LandmarkStream/StreamerQA
GitHub: https://github.com/LandmarkStream/StreamerQA

## Files

| Path | What it is |
|---|---|
| `data/train.jsonl` | 2,250 records |
| `data/validation.jsonl` | 119 records |
| `SOURCES.md` | every fact the answers rely on, with source URL and date read, then the question-pattern URLs |
| `assets/` | the charts on this page |
| `scripts/validate.py` | checks the data (Python 3, standard library only) |
| `scripts/make_charts.py` | redraws the charts from the data (needs matplotlib) |
| `LICENSE` | CC0 1.0 Universal |

## Checking it

```
python3 scripts/validate.py data SOURCES.md
python3 scripts/make_charts.py data assets
```

The first checks every record's fields, values, ids and message order, and that every source id is in `SOURCES.md`, then prints counts by category, kind, platform and tool. The second redraws the five charts from the data.

## Reporting an error

Open an issue on GitHub or a discussion on Hugging Face with the record `id`, what is wrong, and a link to the current official page. Corrections to prices and rules are welcome; they will be fixed in the next dated release.

## Licence

The dataset text is released under CC0 1.0 Universal (public domain dedication). Product and platform names are trademarks of their owners and are used only to refer to those products; no endorsement by any of them is implied.
