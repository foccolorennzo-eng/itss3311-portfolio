# A7 – Hero Builder Part 3: Battle Report

## What it does
Loads a saved hero, asks for a level and a number of rounds, simulates the battle, and prints a battle report. The report shows total damage, average damage per round and whether the hero leveled up. The focus is on not crashing:
- **Bad input.** `get_level()` and `get_rounds()` use `try/except ValueError` and keep asking until they get a valid number (level 1–20, rounds 0 or more).
- **Zero rounds.** `average_damage()` catches `ZeroDivisionError`, so a hero who fled shows an average of 0.
- **Missing or damaged save file.** `load_hero()` uses `try/except/else/finally` and falls back to a guest hero.
- **assert versus exceptions.** Asserts guard values my own code computes, such as a negative bonus or total, which would mean a bug. Exceptions handle mistakes the user can make.
- **Tests.** Five test functions run automatically at startup. They cover boundary cases like exactly 100 XP and the level-20 cap, and they check that bad internal values are rejected.

## How to run
```bash
python3 battle_report.py
```
The program prints `All tests passed!` first, then asks for input. Try entering `abc`, `25` or `0` rounds to see the error handling.

## Screenshot
![A7 running](screenshot.png)

## Discussion
**Prompt:** When should code raise an exception, and when should it use an assertion?

I raise an exception when the user makes a mistake, like typing "abc" when asked for a hero's level. That can happen in normal use, so the program should catch it and ask again. I use an assert for things that can only go wrong if my own code has a bug, like a hero's health dropping below zero after I've already limited it to 0. If that assert fails, the user didn't do anything wrong; it means I need to fix my code.

## Honesty note
This assignment started from an instructor-provided starter file. I completed it myself and didn't use AI tools to write the code. I removed the unused DEBUG NOTE placeholder from the template for this portfolio copy.
