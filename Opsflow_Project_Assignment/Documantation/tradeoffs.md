**Trade-offs**:


    I used an LLM instead of keyword rules because it understands different ways of describing a problem. The downside is that it needs internet and API usage, and its answers can vary.

    Gemini picks the category and priority in one call. This is faster, cheaper and needs less code, but it's harder to tune each one separately.

    Pydantic structured output ensures only the allowed categories and priorities are accepted. It can't guarantee that the chosen value is correct.

    SQLite is easy to use because there's no server to set up, but it isn't suited to many users writing at the same time.

    The terminal interface is simple to run and explain, though it isn't friendly for factory staff.

    The four fixed categories match the brief and make reporting easy. Some problems, such as hydraulic faults, may not fit well.

    If an API call fails, nothing is saved. This avoids incomplete records, but the user has to enter the complaint again. 


--------------------------------------------------------------------------------------------
------------------------------------for Task 2:---------------------------------------------
--------------------------------------------------------------------------------------------

    A local embedding model is free, but needs a large first download.

    ChromaDB is easy to set up, but this local setup is not designed for many users.

    Rebuilding the index keeps data fresh, but slows startup as documents grow.

    Small chunks give focused results, but may split related information.

    Top 3 retrieval keeps the prompt short, but may miss useful chunks or include unrelated ones.

    A terminal app keeps the code simple, but is less friendly than a web interface.

    The prompt tells Grok to use only the documents, but this cannot guarantee a correct answer.