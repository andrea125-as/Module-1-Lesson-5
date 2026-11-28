# Module-1-Lesson-5


# Pushbutton Passive Buzzer System

## Project Description
This project uses an Arduino Uno, a pushbutton, and a passive buzzer. When the pushbutton is pressed, the buzzer produces a 500 Hz sound. When the button is released, the buzzer stops.

## Objectives
- Learn how to use a pushbutton as an input.
- Control a passive buzzer using the tone() function.
- Understand how INPUT_PULLUP works.
- Change the buzzer frequency to 500 Hz.

## Components
1. Arduino Uno
2. Breadboard
3. Passive buzzer
4. Pushbutton
5. Jumper wires

## Circuit Connections

| Component | Arduino Pin |
|---|---|
| Buzzer positive (+) | D9 |
| Buzzer negative (-) | GND |
| Pushbutton terminal 1 | D2 |
| Pushbutton opposite terminal | GND |

**Important:** Connect the pushbutton using opposite sides of its internal switch. Do not connect two pins that are already internally connected.

## How It Works

- The Arduino reads the pushbutton using INPUT_PULLUP.
- When the button is pressed, the input reads LOW.
- The tone() function produces a 500 Hz sound through the buzzer.
- When the button is released, noTone() stops the sound.

## Expected Output

| Button Condition | Buzzer Output |
|---|---|
| Pressed | Sounds at 500 Hz |
| Released | Silent |

## Files Included
- `diagram.json` – Wokwi circuit layout
- `sketch.ino` – Arduino program
- `app.py` – Streamlit simulation
- `README.md` – Project documentation

## How to Run the Streamlit App

1. Install Streamlit:
   `pip install streamlit`
2. Open the project folder.
3. Run:
   `streamlit run app.py`

**Note:** The Streamlit app only simulates the button and buzzer status. The Arduino sketch controls the actual buzzer in the circuit.
