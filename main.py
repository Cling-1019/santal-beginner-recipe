import os

TEXT = """Santal at the kitchen table, beginner batch (100 g total)
You need: sandalwood oil 12 g, cedarwood oil 6 g, cardamom oil 2 g,
iris oil 3 g, violet leaf 1 g, ambroxan 7 g, papyrus oil 2 g,
leather accord 2 g, perfumer's alcohol 65 g.
Steps: 1) Put the alcohol in a clean glass bottle. 2) Add the sandalwood,
cedar and ambroxan, swirl until clear. 3) Add iris, papyrus and leather,
then cardamom and violet last. 4) Cap, label with the date, and cure
three full weeks in a dark drawer, shaking once a week. 5) Spray a paper
strip first; if it smells sharp, give it another week.
Safety warning: patch-test on skin for 24 hours before wearing, never
spray near eyes or flame, and keep the bottle away from children."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
