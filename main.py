import os

PITCH = """Name: Slackwater
Hook: Every twenty seconds the sea swallows your island garden whole, floating your seeds to new beds while you sprint the shrinking sandbars to harvest before the paths drown.
Core loop: At low tide you sprint over wet mud planting rice and kelp, then wade after floating baskets as the flood returns, snatch ripe crops from shrinking sandbars, and replant the seeds the water dropped in unexpected places.
Why replay: Beds stay where the tide planted them, so each flood designs the next garden; the moon rewrites tide height and timing daily over a 28-day cycle, drowned beds breed salt-tolerant strains, and a monthly king tide exposes heirloom seeds in a wreck bed."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
