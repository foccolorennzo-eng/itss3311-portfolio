# A5 – Hero Functions

## What it does
A menu-driven text RPG helper built from three reusable functions:
- `create_hero(name, role="Warrior")` announces a new hero, with a default role.
- `roll_damage(weapon, bonus=0)` rolls 1–10 damage, adds a bonus, and returns a message.
- `level_up(current_level, xp_earned=50)` levels the hero up when XP reaches `level × 100`.

When it starts, it runs sample calls with default and custom arguments. Then it opens a menu (1, 2, 3 or Q) that loops until you quit.

## How to run
```bash
python3 hero_functions.py
```
Needs Python 3 and nothing else.

## Screenshot
![A5 running](screenshot.png)

## Known limitation
Typing a non-number for the bonus, level or XP crashes the program (`ValueError`). I fixed this kind of problem in [A7](../A7-battle-report/).

## Discussion
**Prompt:** Why do well-designed functions return values instead of printing them?

When `roll_damage` returns its message, the rest of the program gets to choose what to do with it. It could print it, but a scoreboard could also save it, a store could check the damage number to price an item, or a test could check that it's correct. If the function printed the message itself, it would only work for showing text on the screen, and nothing else could reuse the result. Returning keeps the function flexible: it does one job (working out the damage) and leaves showing the result to other code.

## Honesty note
I wrote this code myself for the assignment. I didn't use AI tools or outside code to write it.
