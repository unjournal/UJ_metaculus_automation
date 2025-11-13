"""
Examine a Metaculus question structure to understand required fields.
"""

import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.api import MetaculusClient


def main():
    client = MetaculusClient()

    # Get a question from the Unjournal community
    print("Fetching questions from Unjournal community...\n")
    questions = client.get_questions(community='unjournal', limit=1)

    if questions.get('results'):
        question_id = questions['results'][0]['id']
        print(f"Examining question ID: {question_id}\n")

        # Get detailed question data
        question = client.get_question(question_id)

        # Print the full structure
        print("=" * 80)
        print("FULL QUESTION STRUCTURE:")
        print("=" * 80)
        print(json.dumps(question, indent=2, default=str))

        # Print key fields
        print("\n" + "=" * 80)
        print("KEY FIELDS:")
        print("=" * 80)
        for key in question.keys():
            print(f"  - {key}")


if __name__ == "__main__":
    main()
