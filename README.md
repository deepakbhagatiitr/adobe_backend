# Adobe Backend Sketch

Minimal Flask service that exposes suggestion payloads for facial expression
experimentation and masking concepts.

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export FLASK_DEBUG=1  # optional, enables auto reload
python app.py
```

The server listens on `http://localhost:5000` by default.

## Available Endpoints

| Method | Path                | Description                                     |
| ------ | ------------------- | ----------------------------------------------- |
| GET    | `/health`           | Lightweight readiness probe.                    |
| GET    | `/api/suggestions`  | All topics (returns `items`).                   |
| GET    | `/api/suggestions?topic=facial-expression-variation` | Filter to a specific topic id. |

Sample filtered response:

```json
{
  "id": "facial-expression-variation",
  "title": "Facial Expression Variation",
  "summary": "Stretch a character's emotion range while keeping anatomy grounded.",
  "focus": [
    "character",
    "emotion",
    "beats"
  ],
  "ideas": [
    {
      "name": "Baseline to Burst",
      "steps": [
        "Start with a neutral anchor pose for the character.",
        "Incrementally dial micro-expression shifts (eyebrow, eyelid, lip corners).",
        "Finish with an exaggerated extreme that still reads from a distance."
      ],
      "masking_notes": "Keep eyes unobstructed so subtle muscle cues remain readable.",
      "lighting_tip": "Use a rim light to trace silhouette changes between expressions."
    }
  ]
}
```

we can  extend `suggestion_store.py` to add more topics or swap in a database
later.

