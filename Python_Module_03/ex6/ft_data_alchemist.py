import random


def main():
    print("=== Game Data Alchemist ===\n")

    # Initial list
    players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
               'Gregory', 'john', 'kevin', 'Liam']
    print(f"Initial list of players: {players}")

    # 1. Capitalize all names
    all_cap = [name.capitalize() for name in players]
    print(f"\nNew list with all names capitalized: {all_cap}")

    # 2. Keep only already capitalized names
    only_cap = [name for name in players if name[0].isupper()]
    print(f"\nNew list of capitalized names only: {only_cap}")

    # 3. Create score dictionary
    scores = {name: random.randint(0, 1000) for name in all_cap}
    print(f"\nScore dict: {scores}")

    # 4. Calculate average
    avg = sum(scores.values()) / len(scores)
    print(f"\nScore average is {round(avg, 2)}")

    # 5. Filter high scores
    high_scores = {
        name: score for name, score in scores.items() if score > avg
    }
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
