# job-agent

A small AI agent that reads job adverts, compares them with a candidate profile
and writes a ranked report with matching and missing skills.

## How it works
The model is given four tools (read profile, list adverts, read advert, save report).
It chooses which to call; the program runs them and returns the results until the
model is finished. Python standard library only.

## Run
1. Edit `profile.txt` and add adverts as `.txt` files in `adverts/`.
2. Set your Claude API key: `export AI_API_KEY=...`
3. `python3 agent.py` then open `report.md`.

## Test (no key needed)
`python3 -m unittest -v`

## Safety and limits
- The model can only read the listed adverts and the profile.
- The loop stops after 10 steps.
- Rankings are model opinions and need human checking.
- Quality has not been formally evaluated yet.
