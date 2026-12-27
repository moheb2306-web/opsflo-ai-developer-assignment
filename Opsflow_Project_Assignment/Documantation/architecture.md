**Architecture**

Overview:

A terminal app that takes a maintenance complaint in plain English, asks Gemini (through LangChain) for a category and priority, and saves the result in SQLite.

Flow
User complaint
    --> main.py        takes the input
    --> classifier.py  sends prompt.py instructions + complaint to Gemini
    --> models.py      checks the answer has allowed values
    --> database.py    saves it to maintenance.db
    --> main.py        prints/returns the result as JSON


Files:-
    main.py	            Entry point, chat loop and test run
    classifier.py	    LangChain chain: prompt, Gemini, structured output
    prompt.py	        Rules for category and priority
    models.py	        Pydantic model of the answer
    database.py	        Creates the table, saves and reads complaints