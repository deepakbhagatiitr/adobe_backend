"""
Currently an In-memory data store for creative suggestion payloads.
"""

from __future__ import annotations

from typing import Dict, List, Optional

Suggestion = Dict[str, object]


class SuggestionStore:

    def __init__(self, suggestions: Dict[str, Suggestion]) -> None:
        self._suggestions = suggestions

    def all(self) -> List[Suggestion]:
        # for all suggestions
        return [
            {"id": key, **value}
            for key, value in self._suggestions.items()
        ]

    def get(self, key: str) -> Optional[Suggestion]:
        # for single suggestion
        suggestion = self._suggestions.get(key)
        if suggestion is None:
            return None
        return {"id": key, **suggestion}


SUGGESTION_DATA: Dict[str, Suggestion] = {
    "facial-expression-variation": {
        "title": "Facial Expression Variation",
        "summary": "Stretch a character's emotion range while keeping anatomy grounded.",
        "focus": ["character", "emotion", "beats"],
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
            },
            {
                "name": "Emotion Dial",
                "steps": [
                    "Lay out a 5-frame arc from subdued to intense.",
                    "Assign a narrative beat to each frame (anticipation, reveal, payoff, cooldown).",
                    "Mirror the jaw drop and eyebrow height to sell escalation."
                ],
                "masking_notes": "Swap semi-transparent visor layers to show how fabric affects readability.",
                "lighting_tip": "Color shift the key light across frames to reinforce beat changes."
            }
        ]
    },
    "masking": {
        "title": "Masking & Conceal/Reveal",
        "summary": "Explore how masks change silhouette readability and emotional clarity.",
        "focus": ["masking", "reveal", "texture"],
        "ideas": [
            {
                "name": "Dual Layer Mask",
                "steps": [
                    "Block out a rigid outer mask that carries graphic shapes.",
                    "Add an inner flexible layer that moves with cheeks and brow.",
                    "Animate a peel-back moment to reveal intent."
                ],
                "masking_notes": "Contrast matte inner material against glossy exterior for depth.",
                "lighting_tip": "Pulse underlighting during the reveal to silhouette the eyes."
            },
            {
                "name": "Emotion Proxy",
                "steps": [
                    "Translate mouth/eye motion into mask glyphs (LED strips, etched slots).",
                    "Map each expression to a glyph state so storytelling stays clear.",
                    "Overlay atmospheric particles to emphasize mask projection."
                ],
                "masking_notes": "Reserve strong glyph contrast for the highest-intensity beats.",
                "lighting_tip": "Backlight the glyphs so they pop even in low-light scenes."
            }
        ]
    }
}

store = SuggestionStore(SUGGESTION_DATA)

