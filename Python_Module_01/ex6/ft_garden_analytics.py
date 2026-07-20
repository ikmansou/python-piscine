# ft_garden_analytics.py

class Plant:
    class _Stats:
        def __init__(self):
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0

        def display(self):
            print(
                f"Stats: {self.grow_calls} grow, "
                f"{self.age_calls} age, {self.show_calls} show"
                )

    def __init__(self, name, height, age):
        self.name = name
        self._height = float(height)
        self._age = int(age)
        self._stats = Plant._Stats()

    def grow(self, amount):
        self._height += amount
        self._stats.grow_calls += 1

    def age(self, days):
        self._age += days
        self._stats.age_calls += 1

    def show(self):
        print(f"{self.name}: {self._height}cm, {self._age} days old")
        self._stats.show_calls += 1

    def display_stats(self):
        self._stats.display()

    @staticmethod
    def is_older_than_year(days):
        return days > 365

    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = False

    def bloom(self):
        if self._height > 20:
            self.bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class TreeStats(Plant._Stats):
    def __init__(self):
        super().__init__()
        self.shade_calls = 0

    def display(self):
        super().display()
        print(f"{self.shade_calls} shade")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._stats = TreeStats()

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height}cm long and {self.trunk_diameter}cm wide."
            )
        self._stats.shade_calls += 1

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        if self.bloomed:
            self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def display_plant_stats(plant):
    print(f"[statistics for {plant.name}]")
    plant.display_stats()


# ===== TEST =====

if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print("Is 30 days more than a year?->", Plant.is_older_than_year(30))
    print("Is 400 days more than a year?->", Plant.is_older_than_year(400))

    print("\nObject-Oriented Garden Systems ===")

    # Flower
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_plant_stats(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_plant_stats(rose)

    # Tree
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_stats(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_stats(oak)

    # Seed
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_plant_stats(sunflower)

    # Anonymous
    print("\n=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_plant_stats(unknown)
