
# Name: Lorennzo Melo
# Date: October 12, 2026
# Description: Hero Builder with input validation, saving, and loading heroes.

import random
import re

SAVE_FILE = "hero.txt"


# Function 1: Create a hero (from A5)
def create_hero(name, role="Warrior"):
    return name + " the " + role + " has entered the realm!"


# Function 2: Roll for battle damage (from A5)
def roll_damage(weapon, bonus=0):
    base_damage = random.randint(1, 10)
    total_damage = base_damage + bonus

    message = (
        weapon + " deals " + str(base_damage)
        + " + " + str(bonus) + " bonus = "
        + str(total_damage) + " damage!"
    )
    return message


# Function 3: Level up with experience points (from A5)
def level_up(current_level, xp_earned=50):
    required_xp = current_level * 100

    if xp_earned >= required_xp:
        return current_level + 1
    else:
        return current_level


# Function 4: Validate the hero name
def validate_name(name):
    # This regex allows only letters and spaces.
    pattern = r"[A-Za-z ]+"
    return re.fullmatch(pattern, name) is not None


# Function 5: Validate the hero ID
def validate_hero_id(hero_id):
    # This regex requires exactly 3 letters followed by 3 digits.
    pattern = r"[A-Za-z]{3}[0-9]{3}"
    return re.fullmatch(pattern, hero_id) is not None


# Function 6: Validate the guild email
def validate_email(email):
    # This regex checks for text, @, a domain, and a domain ending.
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    return re.fullmatch(pattern, email) is not None


# Function 7: Ask for a valid hero name
def get_hero_name():
    while True:
        name = input("Enter hero name: ").strip()

        if validate_name(name):
            return name
        else:
            print("Invalid name -- letters and spaces only. Try again.")


# Function 8: Ask for a valid hero ID
def get_hero_id():
    while True:
        hero_id = input(
            "Enter hero ID (3 letters + 3 digits, e.g. ZAR123): "
        ).strip()

        if validate_hero_id(hero_id):
            return hero_id
        else:
            print("Invalid ID. Use 3 letters followed by 3 digits.")


# Function 9: Ask for a valid email
def get_email():
    while True:
        email = input("Enter guild email: ").strip()

        if validate_email(email):
            return email
        else:
            print("Invalid email. Please enter a valid email address.")


# Function 10: Save the hero to a text file
def save_hero(hero):
    # Write mode creates the file or replaces its previous contents.
    with open(SAVE_FILE, "w") as file:
        file.write(hero["name"] + "\n")
        file.write(hero["role"] + "\n")
        file.write(hero["id"] + "\n")
        file.write(hero["email"] + "\n")

    print("Hero saved!")


# Function 11: Load a saved hero from a text file
def load_hero():
    try:
        with open(SAVE_FILE, "r") as file:
            lines = file.readlines()

        # Make sure the file contains all four required fields.
        if len(lines) < 4:
            return None

        hero = {
            "name": lines[0].strip(),
            "role": lines[1].strip(),
            "id": lines[2].strip(),
            "email": lines[3].strip()
        }

        return hero

    except FileNotFoundError:
        return None


# Function 12: Create a new hero and save it
def create_and_save_hero():
    name = get_hero_name()

    use_default = input(
        "Use default role (Warrior)? (Y/N): "
    ).strip().upper()

    if use_default == "Y":
        role = "Warrior"
    else:
        role = input("Enter role: ").strip()

        while role == "":
            print("Role cannot be empty.")
            role = input("Enter role: ").strip()

    hero_id = get_hero_id()
    email = get_email()

    hero = {
        "name": name,
        "role": role,
        "id": hero_id,
        "email": email
    }

    print(create_hero(name, role))
    save_hero(hero)

    return hero


# START PROGRAM: Check for a saved hero
hero = load_hero()

if hero is not None:
    answer = input(
        "Saved hero found. Load "
        + hero["name"] + "? (Y/N): "
    ).strip().upper()

    if answer == "Y":
        print(
            "Welcome back, " + hero["name"]
            + " the " + hero["role"]
            + "! (ID: " + hero["id"]
            + ", Email: " + hero["email"] + ")"
        )
    else:
        hero = create_and_save_hero()

else:
    print("No saved hero found. Let's create one!")
    hero = create_and_save_hero()


# Main menu (from A5)
playing = True

while playing:
    print()
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")

    choice = input("Choose an option: ").strip().upper()

    if choice == "1":
        hero = create_and_save_hero()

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
