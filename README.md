# smartphone-simulator
A desktop app that simulates a smartphone, built in Python with a Tkinter interface.
## Features
- Battery and storage levels that update after each action
- A photos app and a digital book library
- Clear error messages for low battery, full storage, and duplicate or missing items

## How it's designed
- Separate classes manage the battery, storage, photos and book library, and a Smartphone class brings them together
- The interface is kept separate from the core logic, so the code is easier to maintain
- Five custom exceptions handle errors
- Test functions check each class

## Built with
Python, Tkinter
