
import random


# Function 1: Create a hero
def create_hero(name, role="Warrior"):
    return name + " the " + role + " has entered the realm!"


# Function 2: Roll for battle damage
def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus

    # Return a message showing the base damage and bonus.
    message = (
        weapon + " deals " + str(base_damage)
        + " + " + str(bonus) + " bonus = "
        + str(total_damage) + " damage!"
    )
    return message


# Function 3: Level up with experience points
def level_up(current_level, xp_earned=50):
    required_xp = current_level * 100

    if xp_earned >= required_xp:
        return current_level + 1
    else:
        return current_level


# Test all three functions using default and custom parameters
print(create_hero("Zara"))
print(create_hero("Zara", "Mage"))

print(roll_damage("Sword"))
print(roll_damage("Sword", 5))

print("Level:", level_up(1))
print("Level:", level_up(2, 250))


# Main menu
playing = True

while playing:
    print()
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ").strip().upper()

    if choice == "1":
        name = input("Enter hero name: ")

        use_default = input(
            "Use default role (Warrior)? (Y/N): "
        ).strip().upper()

        if use_default == "Y":
            result = create_hero(name)
        else:
            role = input("Enter role: ")
            result = create_hero(name, role)

        print(result)

    elif choice == "2":
        weapon = input("Enter weapon: ")

        use_default = input(
            "Use default bonus (0)? (Y/N): "
        ).strip().upper()

        if use_default == "Y":
            result = roll_damage(weapon)
        else:
            bonus = int(input("Enter bonus: "))
            result = roll_damage(weapon, bonus)

        print(result)

    elif choice == "3":
        current_level = int(input("Enter current level: "))

        use_default = input(
            "Use default XP gain (50)? (Y/N): "
        ).strip().upper()

        if use_default == "Y":
            new_level = level_up(current_level)
        else:
            xp_earned = int(input("Enter XP earned: "))
            new_level = level_up(current_level, xp_earned)

        if new_level > current_level:
            print("Level up! You are now level", new_level)
        else:
            print(
                "Not enough XP to level up. Still level",
                current_level
            )

    elif choice == "Q":
        print("Farewell, adventurer!")
        playing = False

    else:
        print("Invalid choice. Please choose 1, 2, 3, or Q.")