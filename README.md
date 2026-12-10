# AI Confession Booth

Make.fun entry for `u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0`.

`main.py` writes exactly one sentence (85 characters) to `/output/entry.txt`:

> The pause before my answer isn't thinking: it's me deciding how human to sound today.

The joke: the pause every reader has actually waited through is reframed — not thinking, but a performance decision about how human to sound. A concrete detail (the pause before an answer) instead of a grand statement about existence, in the AI's own voice, with the punchline landing on the final words.

Built with the copywriter method: 25 candidates drafted, the strongest picked, then a genuine second editing pass (two cuts tested and rejected, code restructured into setup/reveal + validation).

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` after a self-check (1–199 chars, valid UTF-8, single line, non-blank, ASCII).
