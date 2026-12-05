import os

PITCH = """Name: Second Shift
Hook: You race a ghost replay of your best run through a 90-second lunch rush, and it reaches for the same tomato at the exact second you do.
Core loop: You dash across a one-screen kitchen for tomatoes, your ghost beats you to them, so you grab eggs instead, hear the pan sizzle as the next ticket pops, shove past the ghost at the stove, and plate the dish before the bell.
Why replay: The Best-Run Ghost updates every time you win, so your rival is always one step ahead; the Daily Pantry rotates a rare ingredient that rewrites every recipe, and a 30-day win streak fills your Ghost Cookbook with faster ghosts to hunt."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
