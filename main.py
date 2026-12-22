import os

# Cat excuse: the glass was in the sunbeam, so the glass had to go.
# Draft note: a 3 p.m. sunbeam is a cat's scheduled appointment.
# Moving it to the floor is stated as a favour, not a crime.
# The shouting blocking the sunbeam makes the human the problem.
# Not sorry, one line, cat logic throughout.
# Revision: no gravity or physics stock lines; sunbeam only.
TEXT = (
    "The water glass was blocking my 3 p.m. sunbeam, so I moved it "
    "to the floor, where your shouting has now blocked the sunbeam instead."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
