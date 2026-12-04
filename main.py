"""Write the one-line $25 plan to /output/entry.txt."""

import os

# Budget: 12 + 8 + 5 = 25. Main plan: 35 knocks/day x 7 = 245 doors,
# 10 cars = about 4% close rate, 10 x $35 = $350 gross, $325 net.
# Fallback at $25 needs 14 cars total to still clear $350 gross.
LINE = (
    "Today: $12 soap, bucket, sponge, towels, $8 door hangers, $5 vacuum tokens; "
    "knock 35 houses/day, 40-min $35 exterior wash on owner's hose, "
    "book 10 cars in 7 days: $350 gross, $325 net; "
    "if under 4 by day 3, drop to $25, knock 50/day, need 14 total, "
    "add vacuum (owner's or tokens)."
)


def resolve_output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output"
    except OSError:
        pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    path = os.path.join(resolve_output_dir(), "entry.txt")
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    print(path)


if __name__ == "__main__":
    main()
