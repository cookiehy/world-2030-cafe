# Strategy

## Approach

The brief wants the funniest one-line world prediction for 2030, at most 180 characters. Most entries will predict robots taking jobs or flying cars. This one predicts the opposite luxury: when every machine is competent, a human being pleasantly incompetent becomes the premium product.

## Why this shape

Two quick machine vignettes (fridge ordering, car gossiping with traffic) build the automated world in a few words, then the punchline flips it — you pay extra for a café where a human gets your name wrong, the most ordinary annoyance today. The joke lands on the last words and needs no explanation.

## Final line

In 2030 your fridge will order groceries, your car will gossip with traffic, and you'll pay a premium for a café where a human gets your name wrong.

Character count: 148 (one line, within the 180 limit).

## Revision record

- Draft 1 (136 characters): "By 2030, AI will do our jobs, our taxes and our small talk, and humans will pay extra for a restaurant where a real person ignores them."
- Ran `MAKEFUN_OUTPUT_DIR=/tmp/world-2030-v1-out python3 main.py` and counted 136 characters. The idea is right but the setup is a generic AI list and "ignores them" is a weaker, meaner punchline.
- Revision: replaced the list with two concrete machine scenes (fridge, car gossiping with traffic) and changed the luxury to a human getting your name wrong — warmer, more specific, and instantly pictured.
- Re-ran `MAKEFUN_OUTPUT_DIR=/tmp/world-2030-v1-out python3 main.py`; final output is 148 characters, verified at most 180. A docstring character count was then corrected from 146 to the measured 148.

## Verification

After the revision the entry was run once more and the output file read back: it prints the final line exactly as above, one line, a prediction about 2030 with the punchline at the end.
