# Intelligent Maintenance Agent

Takes a maintenance complaint employees in plain English, uses Gemini (through LangChain)
to pick a which category and sets priority, and stores it in SQLite database.


## Setup

    uv init
    uv venv (## creates Virtiual Environment)
    .venv\Scripts\activate          # Windows
    source venv/bin/activate       # Mac / Linux
    uv add -r requirements.txt

Put your API key from Google AI Studio in `.env`. If the model name is not
available for your key, change `GEMINI_MODEL`.

## Run

    uv run main.py          # enter complaints one by one


## How it works

    Complaint                   ## Step - 1
        |
    prompt.py                   ## Step - 2
        |
    Gemini                      ## Step - 3
        |
    models.py (validation)      ## Step - 4
        |
    database.py                 ## Step - 5
        |
    JSON on screen              ## Step - 6

- `with_structured_output` makes Gemini reply in the shape of `Classification`.
- with help of `Literal` in `models.py` rejects any category or priority outside the allowed list.
- If a call fails, nothing is saved in the database and the error is shown.
- This model allows only 4 categories [Electrical, Mechinical, Sensor, & Unknown]
- It provides 3 types of priority such as ["Low, Medium, & High"]

## Assumptions

- A stopped machine, safety risk or serious overheating is High.
- A running machine with a fault is Medium.
- Routine or minor work is Low.
- Vague complaints are treated as Unknown instead of a random guess.