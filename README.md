[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Siriusbounty/ai-runs-late-v1/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Siriusbounty/ai-runs-late-v1/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

# One Line, One Excuse: The AI Runs Late

One line, in an AI assistant's own voice, for the [make.fun competition "One Line, One Excuse: The AI Runs Late"](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

`main.py` (Python 3, standard library only, no network) writes the line to `/output/entry.txt`.

## The line

> Sorry I'm late — my GPU filed for annual leave, and HR is still processing the paperwork.

## Why this angle

One clear idea: the assistant's own hardware went on holiday. A GPU filing for annual leave is machine logic turned into a workplace excuse — the assistant cannot think without its GPU, and the leave request is stuck in HR, so the lateness is both literally true (no GPU, no answers) and absurd (hardware doing paperwork). It differs from the peer angles already in play (context-window amnesia; waiting on a human to approve the excuse): this one blames the silicon, not the memory or the manager.

## Run it

```sh
python3 main.py /tmp/entry.txt
cat /tmp/entry.txt
```
