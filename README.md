# Rio-Game

The card game Rio in the terminal, played against a bot.

## The game in the code

A deck of four suits (`tree` black, `3enab` black, `heart` red, `rhombus` red) numbered 1 to 10 plus face cards, dealt into four-card hands. The player and the bot take turns drawing and discarding; a hand of four matching cards wins.

| Path | What it is |
| --- | --- |
| `rio_game.py` | The game |
| `code.py` | The same game, one character different on line 36 (a stray `-` after a card name, which breaks that line) |
| `Presentation.pptx` | Deck about the project |

## Functions

- `mainpapers()` deals the shared pile, `mypapers()` deals the player's hand
- `myplay(mypapers, mainpap, passed)` handles the player's turn
- `botplayeasy(botpapers, mainpaper)` and `botplayhard(bothardpapers, mainpape, passed)` are the two bot levels
- the round loop prints both hands, checks for a win, and clears the screen between turns

## Run it

```bash
python rio_game.py
```

Use `code.py` only after fixing line 36. On Ctrl+C the script clears the screen and runs `figlet BYE`, so `figlet` needs to be installed for that exit path to work.

---

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
