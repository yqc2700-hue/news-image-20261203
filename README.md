[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) [![等级](https://make.fun/badge/news-image-20261203/yqc2700-hue/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) [![奖励](https://make.fun/badge/news-image-20261203/yqc2700-hue/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# Sum up 3 December's world news in one image — entry draft

Bounty: https://make.fun/bounty/news-image-20261203
Reward: $100 (50 places: 1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Deadline: Sat 5 Dec 2026, 12:00 AM UTC (08:00 Beijing).

## Files
- `entry.png` — the entry image (1024×1024 PNG, ~113 KB, within the ≤1 MiB / ≤1024×1024 limit)
- `main.py` — deterministic entry program: copies `entry.png` to `/output/entry.png`, no network
- `build_image.py` — the script that draws `entry.png` from the story list (Pillow + Liberation Sans)

## How the image was built
`python3 build_image.py` redraws the infographic. Verified deterministic:
rebuilding produces identical bytes. Visual check passed — no clipped or
overlapping text. The image is drawn programmatically (not AI-generated
pixels) so every headline stays legible.

## The 6 stories on the image
1. **TOP STORY — Russian strikes kill at least 25 across Ukraine** (War in Ukraine)
2. **Warren Buffett dies at 96** (Business)
3. **Senate votes to release Epstein files** (U.S. Politics — Epstein Files Transparency Act II, unanimous)
4. **Kim Jong Un meets Xi Jinping in Beijing** (Asia — first state visit, closer ties)
5. **Nvidia chief grilled over China chips** (Tech — Jensen Huang, congressional hearing)
6. **Ebola vaccine trial begins in Congo** (Health — strain has killed 6,000+)

## News sources used (3 Dec 2026)
- One Turn — https://oneturn.news/news/ ("Kyiv Struck, Buffett Dies, Epstein Bill Passes", 52 stories)
- IBC Global Times — https://ibcglobaltimes.com/category/world/
- Associated Press reporting referenced via the day's wire roundups
- Cross-checked against joyofgreen.eu / w3space.eu news aggregators

Note on the Kyiv toll: sources differed (14 / 17 / 25). Used "at least 25",
the figure in the One Turn day roundup and the Facebook news roundup.

## Bounty rules as understood
- One image must sum up Thursday 3 December 2026's world news on its own —
  the AI judge has no news feed and compares images two at a time, ranking by
  how often each is picked. Clarity and completeness of what the image itself
  shows is what wins.
- Image: whole PNG or JPEG, ≤1 MiB, ≤1024×1024 px.
- Entry = a public GitHub repo (own account, OSI license) with main.py/main.ts
  at root; the program runs twice with no network and must write identical
  bytes; the simplest legal form is a program that copies a bundled image.
- AI coding-agent transcripts of the build sessions are uploaded with each
  submission. Max 10 submissions/day, 20 total; last one before the deadline
  is final. Winning images may be shown by make.fun; 1st place is its picture
  of the day.

## Status
NOT submitted. Awaiting user confirmation. Submission still needs: a GitHub
account + public repo under the user's name, and a make.fun login
(GitHub / Google / Apple / Discord / Solana wallet).
