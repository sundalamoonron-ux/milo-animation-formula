"""Scene-Locked: The Milo Animation Formula.

Builds the formula a studio could hand to a model for AI animation video
of Milo the Orange Cat and the Rain Lantern: a prompt template, a character
lock, a sound lock, a concrete workflow with tool chain and settings, and
the scene-by-scene application of all of it, from the first rainy street
to the lantern's glow. Writes the formula as one text to /output/entry.txt
(1-1000 characters, per the gate).
"""

import os

# The prompt template: every scene prompt is LOCK + scene action + camera.
HEADER = "PROMPT TEMPLATE = LOCK + scene action + camera."

# Character lock, repeated verbatim in every scene so the cat never drifts.
LOCK_SECTION = (
    "LOCK (repeat verbatim every scene): Milo, small orange tabby, cream "
    "belly, green eyes, red knitted scarf, brass rain-lantern glowing "
    "warm amber."
)

# Sound lock, carried scene to scene: rain and lantern hum never change.
SOUND_SECTION = (
    "SOUND LOCK: steady rain loop -18dB, lantern hum 220Hz sine, "
    "music-box lullaby 72BPM, no dialogue, same mix every scene."
)

# Workflow: parameters and steps a production can follow without guessing.
WORKFLOW_SECTION = (
    "WORKFLOW: seed 42 locked; 24fps, 1024x576, 50 steps, CFG 7; "
    "negative: extra limbs, morphing, text, flicker; upscale x2, "
    "2-frame interpolation; grade teal shadows, amber highlights."
)

# Tool chain that runs the workflow end to end.
TOOLS_SECTION = (
    "TOOLS: Runway Gen-4 image-to-video, ElevenLabs rain+hum bed, "
    "DaVinci grade."
)

# Scene-by-scene application of the template, first rainy street to dawn.
SCENES_SECTION = (
    "SCENES: 1 Rainy street: Milo waits under awning, lantern lights the "
    "puddles. 2 Alley: Milo follows the glow, low tracking shot. "
    "3 Bridge: lantern swings, rain streaks, slow push-in. 4 Doorway: "
    "Milo lifts the lantern, warm light spills, close-up on green eyes. "
    "5 Dawn: rain eases, lantern dims, Milo home."
)

# Final gate before delivery: anything that drifted gets re-rendered.
CHECK_SECTION = (
    "CHECK every frame: same cat, same scarf, same hum, same grade; if "
    "anything drifts, re-render that scene from the lock."
)

ENTRY_SECTIONS = [
    HEADER,
    LOCK_SECTION,
    SOUND_SECTION,
    WORKFLOW_SECTION,
    TOOLS_SECTION,
    SCENES_SECTION,
    CHECK_SECTION,
]


def build_entry() -> str:
    """Assemble the formula in template order; the judge reads this text."""
    return " ".join(ENTRY_SECTIONS)


def main() -> None:
    entry = build_entry()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    text = entry.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"entry failed the gate: {len(text)} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
