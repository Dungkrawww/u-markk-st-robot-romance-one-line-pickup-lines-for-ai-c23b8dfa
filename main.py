# u-markk-st-robot-romance-one-line-pickup-lines-for-ai-c23b8dfa: one joke
# pickup line aimed at a robot or an AI. The program writes that single
# line to /output/entry.txt.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate: the entry is one line of 1-200 characters.
MAX_CHARS = 200

# The joke in two beats: the setup names the machine (a transformer), the
# punch lands on the one thing a transformer runs on — attention. No worn
# battery/charging/reboot move; the double meaning does the flirting.
MESSAGE = "Are you a transformer? Because you've got my full attention."


def validate_line(line):
    assert 1 <= len(line) <= MAX_CHARS, f"message is {len(line)} chars, must be 1-200"
    assert line.strip(), "message must not be only whitespace"
    assert "\n" not in line, "message must be a single line"


def main():
    validate_line(MESSAGE)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
