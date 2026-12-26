[![make.fun · u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/Kikuk00/makefun-u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/rank.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/Kikuk00/makefun-u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/reward.svg)](https://make.fun/bounty/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220?utm_source=github&utm_medium=readme&utm_campaign=u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)

# The Slow-Motion Blink Defence

Everyone has felt a meeting slide deck pull their eyelids down like
blinds. This entry turns that exact moment into the excuse itself:
the nap gets reframed as one heroic, extremely slow blink, and the
head-nodding that gave the game away becomes the punchline.

## What the program does

Running `main.py` with Python 3 does three small things:

1. It holds the one-line excuse as a constant.
2. It sanity-checks that line: non-blank, genuinely a single line,
   and inside the 160-character ceiling for the contest.
3. It writes the line, followed by a newline, to `/output/entry.txt`
   (creating that folder first if it is missing) and echoes the same
   line to standard output.

Only the standard library is involved, so there is nothing to install
and nothing that can drift between runs: every execution produces the
identical excuse, word for word.

## Why this angle

A good caught-napping excuse needs a twist the room can picture
instantly. A blink stretched across dozens of slides is absurd enough
to be funny, yet familiar enough that anyone who has fought sleep
through a quarterly review recognises themselves in it. The closing
worry about whether the nodding read as agreement or as a medical
issue gives the line its second beat without needing a setup.
