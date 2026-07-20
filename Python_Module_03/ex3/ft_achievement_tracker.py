import random


def gen_player_achievements() -> set:
    achievements = [
        "First Steps", "Speed Runner", "Treasure Hunter",
        "Master Explorer", "Survivor", "Sharp Mind",
        "Strategist", "Unstoppable", "Untouchable",
        "Boss Slayer", "Collector Supreme", "World Savior",
        "Hidden Path Finder", "Crafting Genius"
    ]
    count = random.randint(4, 9)
    return set(random.sample(achievements, count))


def main():
    print("=== Achievement Tracker System ===\n")

    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    # print players
    for name, ach in players.items():
        print(f"Player {name}: {ach}\n")

    # all achievements
    all_ach = set()
    for ach in players.values():
        all_ach = all_ach.union(ach)

    print(f"All distinct achievements: {all_ach}\n")

    # common
    common = None
    for ach in players.values():
        if common is None:
            common = ach
        else:
            common = common.intersection(ach)

    print(f"Common achievements: {common}\n")

    # unique per player
    for name, ach in players.items():
        others = set()
        for n, a in players.items():
            if n != name:
                others = others.union(a)
        unique = ach.difference(others)
        print(f"Only {name} has: {unique}")

    print()

    # missing
    for name, ach in players.items():
        missing = all_ach.difference(ach)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
