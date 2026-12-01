# ITSS 3311 Portfolio — Lorennzo Melo

Python projects from ITSS 3311 (Fall 2026). Together they show one program, a text RPG "Hero Builder," growing over three assignments: from plain functions, to validated input and saved files, to error handling and automated tests.

| Folder | Project | Main skills |
|---|---|---|
| [A5-hero-functions](A5-hero-functions/) | Hero functions and menu | Functions, default parameters, loops, menus |
| [A6-hero-validation-save-load](A6-hero-validation-save-load/) | Hero Builder with validation and save/load | Regex validation, file I/O, dictionaries |
| [A7-battle-report](A7-battle-report/) | Hero Builder Part 3: Battle Report | try/except, assert, unit tests, defensive file loading |

## Resume bullets

- **A5 – Hero Functions:** Built a menu-driven Python RPG toolkit with three reusable functions (hero creation, damage rolls, XP-based level-ups) that use default and custom parameters, checked with sample calls that run at startup.
- **A6 – Hero Validation & Save/Load:** Extended a Python hero builder with regex validation for names, hero IDs (format `ABC123`) and emails that re-prompts until input is valid, and saved heroes to a text file so they reload on the next run.
- **A7 – Battle Report:** Built a Python battle-report program with try/except input handling and 5 assert-based test functions that run at startup, so bad input, missing or damaged save files, and zero-round battles are all handled without crashing.

## The Career Map card that surprised me most

Card A2 (Profile Card Builder) surprised me most, because I didn't realize until now that asking for a name and age with `input()` was my first real experience with data collection, the same idea behind the sign-up forms and user profiles companies use every day.

## How to run

Each folder has its own README. Everything uses Python 3 and the standard library only:

```bash
cd A7-battle-report
python3 battle_report.py
```

## Honesty note

The code in each folder is my own coursework, and I didn't use AI to write it. A7 began from an instructor-provided starter file. I used an AI assistant (Claude) only to organize this repo and draft the README descriptions, which I reviewed. The discussion answers are written in my own words. This repo has no exam material, grades or personal information.
