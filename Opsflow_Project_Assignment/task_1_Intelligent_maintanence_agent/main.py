import json
import sys
from pathlib import Path

from classifier import classify
from database import create_table, get_all_complaints, save_complaint

OUTPUT_PATH = Path(__file__).parent / "outputs" / "sample_output.json"

TEST_COMPLAINTS = [
    "Motor wiring is damaged",
    "Conveyor belt is making noise",
    "Temperature sensor is not responding",
    "Machine has stopped due to overheating",
    "Something is wrong with the machine",
]


def process(complaint):
    answer = classify(complaint)

    result = {
        "complaint": complaint,
        "category": answer.category,
        "priority": answer.priority,
        "reason": answer.reason,
    }

    record_id = save_complaint(complaint, answer.category, answer.priority)

    print(json.dumps(result, indent=4))
    print(f"Saved to database with id {record_id}\n")
    return result


def run_tests():
    results = [process(complaint) for complaint in TEST_COMPLAINTS]
    OUTPUT_PATH.parent.mkdir(exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(results, indent=4))
    print(f"Sample output written to {OUTPUT_PATH}")


def run_chat():
    print("Type a complaint, 'list' to see saved records, or 'exit' to quit.")
    while True:
        complaint = input("\nEnter maintenance complaint: ").strip()

        if complaint.lower() == "exit":
            break
        if complaint.lower() == "list":
            for row in get_all_complaints():
                print(row)
            continue
        if not complaint:
            print("Please type something.")
            continue

        try:
            process(complaint)
        except Exception as error:
            print(f"Could not process the complaint: {error}")


if __name__ == "__main__":
    create_table()

    if "test" in sys.argv:
        run_tests()
    else:
        run_chat()
