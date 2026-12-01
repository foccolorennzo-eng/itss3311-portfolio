# Hero Builder Part 3: Battle Report
# Name: Lorennzo Melo
# Date: November 4, 2026
# Description: Loads a saved hero, asks for a level and number of rounds,
#   runs a battle, and prints a battle report. Bad input, missing or damaged
#   save files, and zero-round battles are all handled without crashing.
#   Plain assert tests run automatically at startup.

import random

GUEST_HERO = {"name": "Guest", "role": "Warrior"}
SAVE_FILE = "hero.txt"


# ---------- 1. Brought forward from A5 ----------

def roll_damage(weapon, bonus):
    """Roll 1-10 for the weapon, add the bonus, print it, return the total."""
    # assert, not an exception: bonus is computed by MY code (level // 5),
    # never typed by the user, so a negative bonus would mean a bug in my code.
    assert bonus >= 0, "Bonus can't be negative"
    roll = random.randint(1, 10)
    total = roll + bonus
    print(f"{weapon} deals {roll} + {bonus} bonus = {total} damage!")
    return total


def level_up(level, xp):
    """Return level + 1 if xp reaches level * 100 (max level 20)."""
    if xp >= level * 100 and level < 20:
        return level + 1
    return level


# ---------- 2. Handle bad input ----------

def get_level():
    """Keep asking until the user enters a whole number from 1 to 20."""
    while True:
        try:
            level = int(input("Enter hero level (1-20): "))
            if level < 1 or level > 20:
                # exception, not assert: this is bad USER input, not a bug
                raise ValueError("Level out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")


def get_rounds():
    """Keep asking until the user enters a whole number, 0 or more."""
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled): "))
            if rounds < 0:
                raise ValueError("Rounds can't be negative")
            return rounds
        except ValueError:
            print("Invalid rounds. Enter a whole number, 0 or more.")


# ---------- 3. Damage report ----------

def average_damage(total, rounds):
    """Return total / rounds, or 0 if there were no rounds."""
    # assert: total comes from run_battle(), so a negative total is MY bug.
    assert total >= 0, "Total damage can't be negative"
    try:
        return total / rounds
    except ZeroDivisionError:
        # exception: 0 rounds is a valid user choice (the hero fled)
        return 0


# ---------- 4. Load the hero ----------

def load_hero(filename):
    """Read name,role,id,email from the file. Return a hero dict or None."""
    hero = None
    try:
        with open(filename, "r") as file:
            line = file.readline().strip()
        name, role, hero_id, email = line.split(",")  # ValueError if wrong count
    except FileNotFoundError:
        print("No saved hero found. Using a guest hero.")
    except ValueError:
        print("Save file is damaged. Using a guest hero.")
    else:
        hero = {"name": name.strip(), "role": role.strip()}
    finally:
        print("Guild records check complete.")
    return hero


# ---------- 5. Run the battle ----------

def run_battle(weapon, bonus, rounds):
    """Roll damage once per round and return the total."""
    total = 0
    for r in range(1, rounds + 1):
        print(f"Round {r}: ", end="")
        total += roll_damage(weapon, bonus)
    return total


def print_report(hero, level, rounds, total, average, new_level):
    print("===== BATTLE REPORT =====")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    if new_level > level:
        print(f"LEVEL UP! {hero['name']} is now level {new_level}!")
    print("=========================")


# ---------- 6. Tests ----------

def test_average_damage_zero_rounds():
    assert average_damage(15, 0) == 0
    assert average_damage(0, 0) == 0


def test_average_damage_normal():
    assert average_damage(15, 3) == 5.0
    assert average_damage(10, 4) == 2.5


def test_average_damage_negative_total():
    raised = False
    try:
        average_damage(-5, 2)
    except AssertionError:
        raised = True
    assert raised, "average_damage should reject a negative total"


def test_level_up():
    assert level_up(1, 99) == 1    # just under
    assert level_up(1, 100) == 2   # exact-XP boundary
    assert level_up(1, 150) == 2   # over
    assert level_up(5, 500) == 6   # exact boundary at a higher level
    assert level_up(20, 9999) == 20  # capped at max level


def test_roll_damage_negative_bonus():
    raised = False
    try:
        roll_damage("Sword", -1)
    except AssertionError:
        raised = True
    assert raised, "roll_damage should reject a negative bonus"


def run_tests():
    test_average_damage_zero_rounds()
    test_average_damage_normal()
    test_average_damage_negative_total()
    test_level_up()
    test_roll_damage_negative_bonus()
    print("All tests passed!")


# ---------- Main ----------

def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report!")
    hero = load_hero(SAVE_FILE)
    if hero is None:
        hero = GUEST_HERO
    level = get_level()
    rounds = get_rounds()
    bonus = level // 5
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    xp = total * 10
    new_level = level_up(level, xp)
    print_report(hero, level, rounds, total, average, new_level)


if __name__ == "__main__":
    main()
