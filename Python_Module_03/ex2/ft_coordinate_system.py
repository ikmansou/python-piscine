import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input(
                         "Enter new coordinates as "
                         "floats in format 'x,y,z': "
                         )

        try:
            parts = user_input.split(",")

            if len(parts) != 3:
                print("Invalid syntax")
                continue

            x = float(parts[0].strip())
            y = float(parts[1].strip())
            z = float(parts[2].strip())

            return (x, y, z)

        except ValueError as e:
            # find which part failed
            for p in parts:
                try:
                    float(p.strip())
                except ValueError:
                    print(f"Error on parameter '{p.strip()}': {e}")
                    break


def distance(p1: tuple[float, float, float],
             p2: tuple[float, float, float]) -> float:
    return math.sqrt(
        (p2[0] - p1[0]) ** 2 +
        (p2[1] - p1[1]) ** 2 +
        (p2[2] - p1[2]) ** 2
    )


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    p1 = get_player_pos()

    print(f"Got a first tuple: {p1}")
    print(f"It includes: X={p1[0]}, Y={p1[1]}, Z={p1[2]}")

    center = (0.0, 0.0, 0.0)
    dist_center = distance(p1, center)
    print(f"Distance to center: {round(dist_center, 4)}\n")

    print("Get a second set of coordinates")
    p2 = get_player_pos()

    dist_points = distance(p1, p2)
    print(
        f"Distance between the 2 sets of "
        f"coordinates: {round(dist_points, 4)}"
        )
