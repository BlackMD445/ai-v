# Quality modes

| | Draft | **Standard (default)** | High Quality |
|---|---|---|---|
| When | a quick look at timing and framing; the user asks for a preview | every normal delivery | only when the user asks |
| Render | 540×960 (`--scale 0.5`), quality 0, no motion blur | 1080×1920, quality 0 | 1080×1920, quality 1 (motion blur, extra subframes) |
| Time without a GPU | ~¼ of Standard | ~50 min per 60 s (2 CPU cores, measured) | ~3–6× Standard (estimate) |
| Checks | stills only | stills + full measure | full measure + a second look round |
| Sound | voice only | voice + SFX + loudness pass | same as Standard |

Never move up a mode without a reason the user gave. Never drop below Standard for the final delivery to save time
or tokens: lower the cost by reusing characters, places and sounds instead.
