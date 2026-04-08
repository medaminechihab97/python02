class GardenError(Exception):
    pass


class Plant:

    def __init__(self, name: str, water: int, light: int) -> None:
        self.name = name
        self.water = water
        self.light = light

    def __str__(self) -> str:
        return f"{self.name}: healthy (water: {self.water}, sun: {self.light})"


class GardenManager:

    def __init__(self) -> None:
        self.plants: list = []
        self.water_tank: int = 20

    def add_plant(self, name: str, water_level: int, sunlight: int):
        try:
            if not name:
                raise ValueError("Plant name cannot be empty!")
            if water_level < 0 or water_level > 10:
                raise ValueError(f"Water level {water_level} is invalid")
            if sunlight < 2 or sunlight > 12:
                raise ValueError(f"Sunlight {sunlight} is invalid")
            new_plant = Plant(name, water_level, sunlight)
            self.plants.append(new_plant)
            print(f"Added {name} successfully")
        except ValueError as e:
            print(f"Error adding plant: {e}\n")

    def water_all_plants(self, use_system=True):
        if use_system:
            print("Watering plants...")
            print("Opening watering system")
        try:
            for p in self.plants:
                if self.water_tank <= 0:
                    raise GardenError("Not enough water in tank")
                p.water += 5
                self.water_tank -= 5
                print(f"Watering {p.name} - success")
        finally:
            if use_system:
                print("Closing watering system (cleanup)\n")

    def check_all_health(self):
        print("Checking plant health...")
        for p in self.plants:
            try:
                if p.water > 10:
                    raise ValueError(
                        f"Water level {p.water} is too high (max 10)"
                    )
                if p.water < 1:
                    raise ValueError(f"Water level {p.water} is too low")
                print(p)
            except ValueError as e:
                print(f"Error checking {p.name}: {e}\n")

    def empty_tank(self):
        self.water_tank = 0


if __name__ == "__main__":
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    manager = GardenManager()
    manager.add_plant("tomato", 0, 8)
    manager.add_plant("lettuce", 10, 5)
    manager.add_plant("", 1, 5)
    manager.water_all_plants()
    manager.check_all_health()
    print("Testing error recovery...")
    manager.empty_tank()
    try:
        manager.water_all_plants(use_system=False)
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    finally:
        print("System recovered and continuing...\n")
    print("Garden management system test complete!")
