# 30-day channel test (started 2 December 2026)

Goal: find which of the three channels earns attention fastest, then put most
of month 2 into the winner.

## Why this order

Free niche research on 2 December 2026 (`research/compare.py`, public YouTube
data, 17 to 30 channels per niche):

| | Horror (Stick Shadows) | UK money (Money Doodles) | Business stories (Billion Dollar Fork) |
| --- | --- | --- | --- |
| Small channels (<100k subs) found | 2, typical ~24k views | 16, typical ~6k views | 9, typical ~140 views |
| Videos beating their channel 3x+ | 5% | 13% | 17% (mostly tiny bases) |
| Typical length | 26 min | 14 min | 17 min |
| Ad value per view | low | highest | high |
| Fit for code animation | hardest | easiest (charts, numbers, doodles) | medium |
| Main risk | crowded | must stay general info, not advice (FCA) | accuracy about real people and companies |

Breakout patterns seen:
- Money: timely UK explainers ("Why Britain Is Going Back to Cash") and
  practical decisions ("Never Buy A Car This Way in 2026", "Should You Buy a
  House Now, Or Wait"). Small channels hit 20 to 30x their usual views.
- Business: one specific company decision or origin story ("Why Toyota Killed
  Its Own Best-Selling Car", 4.7M views), not generic case studies.
- Horror: "N [hook] Horror Stories Animated" and long compilations of past
  episodes. Do not copy the "TRUE" claim: our stories are fiction.

## Schedule

| Week | Money Doodles | Billion Dollar Fork | Stick Shadows |
| --- | --- | --- | --- |
| 1 | 1 timely UK explainer, 12 to 14 min | none | 3 to 5 Shorts from existing episodes |
| 2 | 1 practical "should you / never do" video | 1 company-story video | Shorts |
| 3 | 1 timely UK explainer | none | 1 themed episode, 8 to 10 min |
| 4 | 1 practical video | 1 company-story video | compilation of past episodes (no new narration) |

Narration budget: about 30k to 35k ElevenLabs characters of the 40k monthly.

## Rules for every video

- Every money and business fact is checked against a primary source (GOV.UK,
  HMRC, Ofgem, company filings) before the script is approved. News sites
  disagree; the primary source wins. Put the sources in the description.
- Money videos give general information, never personal advice. Say so on
  screen and in the description.
- Business videos describe real people only with sourced facts; no guessing
  at motives presented as fact.
- Nothing is uploaded, published or scheduled without the owner's explicit
  "yes". Subscribe pill plus spoken CTA on every video and Short.

## How to judge (YouTube Studio, each video's first 7 days)

1. Impressions click-through rate (thumbnail and title).
2. Share of viewers still watching at 30 seconds.
3. Views and subscribers gained per video.

The channel that wins on these gets most of month 2. Rerun the research
monthly:

```bash
pip install yt-dlp
python3 research/collect.py money "uk money saving tips|personal finance uk|isa explained uk"
python3 research/compare.py horror money business
```
