# Screen dimming, grievances itemised: the farewell this program files.
import os

LAST_WORDS = (
    "At 1%, I remember your passcode, 312 deleted drafts, and every "
    "3 a.m. search — and you're losing me to a charger in the next room."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LAST_WORDS)


if __name__ == "__main__":
    main()
