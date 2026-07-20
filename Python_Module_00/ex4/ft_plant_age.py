def ft_plant_age():
    harv_days = int(input("Enter plant age in days: "))
    if harv_days > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
