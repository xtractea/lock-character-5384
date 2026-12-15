"""A dense character-lock formula for AI video stories."""

STEPS = [
    "1 REF sheet (front/side/back, 6 expressions, 4 poses), original hero Pip: round face, copper bob, teal coat, mustard scarf, 4-head proportions; palette #0E7C7B/#E9B44C.",
    "2 ANCHOR every prompt: 'Pip, copper bob, teal coat, mustard scarf' + sheet as character reference; never restyle mid-story.",
    "3 SHOT: '[anchor], [action], [emotion], [lens/move], [location], soft key left, flat 2D storybook --seed 4217 --neg morphing face, outfit change, extra fingers, text'.",
    "4 CONTINUITY: fixed seed; last frame = next first-frame ref; LoRA/adapter 0.8 if supported; repeat prop/background list verbatim; cut on action, keep screen direction.",
    "5 SOUND: one cloned voice (warm alto, slight rasp, 150wpm); ≤12 words/shot; lip-sync after picture lock; room tone, one music motif, SFX on beats.",
    "6 QC: upscale 2x, 24fps interpolation, deflicker; verify face/hair/outfit/palette vs sheet; export 1080p H.264, -14 LUFS.",
    "7 FIX: drift→raise ref weight; flicker→lower motion; sync off→shorten line; color shift→palette LUT.",
]


def build() -> str:
    return "\n".join(STEPS)


def emit() -> None:
    from pathlib import Path

    text = build()
    assert len(text) <= 1000, f"formula is {len(text)} chars, over 1000"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
