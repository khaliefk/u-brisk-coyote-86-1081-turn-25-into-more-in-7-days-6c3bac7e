"""Write the one-line $25 plan to /output/entry.txt."""

import os

# Budget: 17 + 8 = 25. Main plan: 35 knocks/day x 7 = 245 doors,
# 7 paid washes = 2.86% close rate, 7 x $35 = $245 gross, $220 net.
# Fallback switches channel to daily Nextdoor posts at $25 and needs
# 6 more paid washes (floor $150 gross even if day 3 ends at zero).
LINE = (
    "Day 1: $17 wash kit, $8 DIY hangers+marker; "
    "knock 35/day eve/weekends, dirty driveway cars, hangers if out; "
    "$35 wash-now, their hose, cash on spot; "
    "7 by day 7=$245; "
    "if <3 by day 3: $25 wash+glass wipe, post Nextdoor daily, 6 more paid."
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
