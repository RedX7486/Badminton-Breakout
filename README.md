# Badminton Breakout

A Breakout-style game built in Python using the Pygame library. Originally made as a personalized birthday gift, this project showcases clean object-oriented code, custom physics, and UI animations.

## Features

* **Custom Physics:** Bounding-box collision detection that fixes standard bouncing bugs and calculates accurate reflection angles.
* **Game States:** Smooth transitions between the Menu, Countdown, Playing, and Win screens.
* **Object-Oriented Design:** Clean code structure using Pygame's Sprite system to separate the Block, Racket, and Shuttle logic.
* **Text Animation:** A custom typewriter effect for the final victory message.

## Controls

* **Move Left:** `Left Arrow` or `A`
* **Move Right:** `Right Arrow` or `D`
* **Start/Pause:** `SPACE`

## How to Play Locally

To run this game on your computer, you need [Python](https://www.python.org/downloads/) installed.

1. **Download the code:**
   ```bash
   git clone [https://github.com/RedX7486/Badminton-Breakout.git](https://github.com/RedX7486/Badminton-Breakout.git)
   cd badminton-breakout


2. **Install the required dependencies:**
   ```bash
   pip install pygame


3. **Run the game:**
   ```bash
   python main.py
