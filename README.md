# Turtle Race Game — v2.0

A desktop Python game based on Ismatullayev Kamronbek's original project idea.
Pick a turtle color, watch six racers compete and track your prediction accuracy.

## Features
- Six colorful racers and a marked track
- Non-blocking timer-based animation
- Replay and persistent prediction statistics
- Seedable race engine for repeatable tests

## Architecture

| Module | Responsibility |
| --- | --- |
| main.py | Application and replay controller |
| config.py | Track dimensions and colors |
| racer.py | Racer model |
| game.py | Race rules and winner selection |
| track.py | Turtle graphics |
| scoreboard.py | JSON score persistence |
| test_v2.py | Headless automated tests |

## Run
Python 3.10+ with Tkinter and a desktop display:
```bash
python main.py
python -m unittest discover -v
```
No real money or wagering. GUI requires a desktop; unit tests do not.
