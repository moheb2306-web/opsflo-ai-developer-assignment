for Task 1:
Authentication, audit logging, PostgreSQL, human approval for critical maintenance decisions

**Production Improvements**


    -Reliability:
        Save the complaint first, then classify, so nothing is lost if the API fails.
        Add retry and timeout settings, and a keyword fallback for dangerous words.

    Accuracy:
        Build a larger labelled test set and measure accuracy after each prompt or model change.
        Send Unknown and High results to a person for review.
    Data:
        Move to PostgreSQL.
        Also store the reason, model name, prompt version and status (open or closed).

    Access and security:
        Add a FastAPI service with login and input length limits.
        Keep the API key in a secrets manager.
        Remove personal details from complaints before sending them to the model.

    Operations:
        Add logging, cost and latency monitoring, and automated tests.
        Alert the maintenance team when a High priority complaint arrives.


--------------------------------------------------------------------------------------------
------------------------------------for Task 2:---------------------------------------------
--------------------------------------------------------------------------------------------


    Add a FastAPI backend and a simple web interface.

    Support PDF and Word documents only.

    Update only new or changed documents instead of rebuilding the index.

    Set a minimum similarity score to reject unrelated questions.

    Show sources inside the final answer.

    Add automated tests and measure retrieval and answer quality.

    Add user login and access control for documents.

    Improve error handling, retries and logging.

    Require a qualified person to verify safety-related answers.