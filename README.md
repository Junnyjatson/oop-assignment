# OOP Assignment — Create Classes & Demonstrate Polymorphism (Python)

This repository contains a beginner-friendly solution and walkthrough for the OOP assignment.

## What is included
- `oop_assignment.py` — a beginner-friendly script demonstrating:
  - Creating classes with constructors
  - Encapsulation (private attributes and properties)
  - Inheritance and overriding methods
  - Polymorphism with the same method name across different classes
- `oop_walkthrough.ipynb` — notebook with step-by-step cells you can run interactively
- `README.md` — this file
- `.gitignore`

## How to run the script
1. Open a terminal in this folder.
2. Run:
```bash
python oop_assignment.py
```
You will see output that walks through creating objects, using methods, and demonstrating polymorphism.

## Quick summary of the code
- `Device` — base class with encapsulated serial number.
- `Smartphone` — subclass of `Device` with methods like `make_call`, `install_app`, `charge`.
- `GamingPhone` — subclass of `Smartphone` that overrides `install_app` to show specialization.
- `Vehicle` and subclasses `Car`, `Plane`, `Boat` — each defines `move()` differently.
- `Animal` and subclasses `Dog`, `Bird`, `Fish` — each defines `move()` differently.
- `perform_moves` function demonstrates polymorphism by calling `move()` on any object that implements it.

## What to submit
1. Create a GitHub repository (e.g. `oop-assignment`) and upload these files.
2. Submit the repo link to your instructor:
```
https://github.com/<your-username>/oop-assignment
```

## What to screenshot (if required)
- Your GitHub repo page with files visible.
- Terminal output after running `python oop_assignment.py`.
- Notebook cells executed in `oop_walkthrough.ipynb` (optional).

If you'd like, I can also add your name/class to the README or create screenshot images for submission.
