# smartphone-simulator
A desktop app that simulates a smartphone, built in Python with a Tkinter interface.

<img width="719" height="497" alt="Smartphone simulator main window" src="https://github.com/user-attachments/assets/b59b7382-a541-49df-89ad-3e15d289b884" />


## Features
- Battery and storage levels that update after each action
- A photos app and a digital book library
- Clear error messages for low battery, full storage, and duplicate or missing items

## How it's designed
- A Smartphone class manages the battery and overall storage, and works with separate classes for the photos app and book library
- The interface is kept separate from the core logic, so the code is easier to maintain
- Five custom exceptions handle errors
- Test functions check each class

## Built with
Python, Tkinter

## How to run
1. Install Python 3
2. Download this repository (Code > Download ZIP) and unzip it
3. Open a terminal in the folder and run `python frontend.py`

