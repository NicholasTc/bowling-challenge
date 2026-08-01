# Bowling Score Calculator

Takes the rolls of a single game of ten-pin bowling and returns the final score.

## Live demo

The calculator can be tried in the browser here (GitHub Pages):

https://nicholastc.github.io/bowling-score-calculator/

Note: GitHub Pages can only serve static files, so the demo page uses a direct
JavaScript port of the same algorithm. The real implementation is in `app.py`.

## How it works

The scoring logic is one function, `calculate_score(rolls)`, in `app.py`.
It walks through 10 frames keeping an index into the list of rolls:

- Strike (first roll is 10): score 10 + the next two rolls, move the index by 1.
- Spare (two rolls add to 10): score 10 + the next roll, move the index by 2.
- Open frame: score the two rolls, move the index by 2.

The bonus rolls in the 10th frame need no special case, because they just sit
at the end of the list and get read as bonuses.

## Run it locally

No dependencies needed, just Python 3.

```
python3 app.py
```

Then open http://localhost:8000 in a browser.

## Run the tests

```
python3 test_app.py
```

The tests cover all the examples from the requirement:

- 20 rolls of 0 -> 0
- 20 rolls of 1 -> 20
- 10 frames of (9, 0) -> 90
- 5, 5, 3, then all zeros -> 16
- 10, 3, 4, then all zeros -> 24
- 12 strikes in a row -> 300 (perfect game)
- plus a spare in the 10th frame with a bonus roll
