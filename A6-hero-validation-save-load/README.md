# A6 – Hero Builder: Validation and Save/Load

## What it does
Builds on A5 by checking user input and saving the hero to a file:
- **Regex validation** with `re.fullmatch`:
  - The name allows only letters and spaces.
  - The hero ID must be exactly 3 letters followed by 3 digits, like `ZAR123`.
  - The guild email must look like `name@domain.tld`.

  Each prompt keeps asking until the input is valid.
- **Saving.** The hero (name, role, ID and email) is written to `hero.txt`.
- **Loading.** On startup the program checks for `hero.txt` and offers to load the saved hero. A missing or incomplete file means it creates a new one instead of crashing.
- The A5 menu for damage rolls and level-ups is still there.

## How to run
```bash
python3 hero_builder_save_load.py
```
Run it twice: the second run finds the saved hero. `hero.txt` is created next to the script, and the repo doesn't track it.

## Screenshot
![A6 running](screenshot.png)

## Discussion
**Prompt:** Real-world parallel: validate, then store, then retrieve. Why do companies check data when it's entered instead of cleaning it later?

Companies like Mailchimp check an email address as soon as it's typed in, because that's when the person who knows the right answer is still there to fix it. If a bad email gets saved, campaigns go to addresses that don't exist, bounce rates go up, and someone has to clean the list by hand later, often without knowing what the real address was. Checking at the start is cheaper, keeps the database trustworthy, and stops one typo from causing problems everywhere else.

## Honesty note
I wrote this code myself for the assignment, building on my A5 functions. I didn't use AI tools or outside code to write it.
