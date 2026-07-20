#!/usr/bin/env python3

class Plant:
    def __init__(self):
        self.name = ""
        self.height = 0.0
        self.age = 0

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = round(self.height + 0.8, 1)

    def age_one_day(self) -> None:
        self.age += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age = 30

    rose.show()

    first_height = rose.height

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age_one_day()
        rose.show()

    growth = round(rose.height - first_height, 1)
    print(f"Growth this week: {growth}cm")
