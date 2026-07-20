# ft_inventory_system.py

import sys


def main():
    print("=== Inventory System Analysis ===")

    inventory = {}
    order = []  # keep insertion order for tie handling

    # parsing
    for arg in sys.argv[1:]:
        if ':' not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue

        parts = arg.split(':')
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue

        item = parts[0]
        qty_str = parts[1]

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            qty = int(qty_str)
        except Exception as e:
            print(f"Quantity error for '{item}': {e}")
            continue

        inventory[item] = qty
        order.append(item)

    # display inventory
    print(f"Got inventory: {inventory}")

    # item list
    items = list(inventory.keys())
    print(f"Item list: {items}")

    # total quantity
    total = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")

    # percentages
    for item in items:
        percent = (inventory[item] / total) * 100
        print(f"Item {item} represents {round(percent, 1)}%")

    # most / least abundant
    most_item = None
    least_item = None

    for item in order:
        if most_item is None or inventory[item] > inventory[most_item]:
            most_item = item
        if least_item is None or inventory[item] < inventory[least_item]:
            least_item = item

    if most_item:
        print(
            f"Item most abundant: "
            f"{most_item} with quantity {inventory[most_item]}"
            )
    if least_item:
        print(
            f"Item least abundant: "
            f"{least_item} with quantity {inventory[least_item]}"
            )

    # add new item
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
