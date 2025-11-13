"""
Attempt to create a test question on Metaculus to understand the API.
"""

import sys
import json
from pathlib import Path
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.api import MetaculusClient


def main():
    client = MetaculusClient()

    # Create a simple test question data
    # This is a minimal example - we'll adjust based on API feedback
    question_data = {
        "title": "TEST: Will this question post successfully?",
        "description": "<p>This is a test question for The Unjournal's Pivotal Questions project. If you see this, please ignore it - it will be deleted shortly.</p>",
        "question": {
            "type": "binary",
            "scheduled_close_time": (datetime.now() + timedelta(days=30)).isoformat(),
            "scheduled_resolve_time": (datetime.now() + timedelta(days=31)).isoformat(),
        },
        "projects": ["unjournal"],  # Try to post to unjournal community
    }

    print("=" * 80)
    print("Attempting to create test question...")
    print("=" * 80)
    print(f"\nQuestion data:\n{json.dumps(question_data, indent=2)}\n")

    # Try different endpoints
    endpoints = [
        "questions/",
        "posts/",
        "questions/create/",
    ]

    for endpoint in endpoints:
        print(f"\n{'='*80}")
        print(f"Trying endpoint: {endpoint}")
        print('='*80)

        try:
            response = client._make_request('POST', endpoint, json=question_data)
            print(f"Status Code: {response.status_code}")
            print(f"Response Headers: {dict(response.headers)}")

            if response.status_code == 201:
                print("\n✓ SUCCESS! Question created!")
                print(json.dumps(response.json(), indent=2))
                return response.json()
            elif response.status_code in [400, 422]:
                print(f"\n✗ Validation Error - This tells us what fields are needed:")
                try:
                    error_data = response.json()
                    print(json.dumps(error_data, indent=2))
                except:
                    print(response.text)
            elif response.status_code == 403:
                print(f"\n✗ Permission Denied")
                print(response.text[:500])
            elif response.status_code == 404:
                print(f"\n✗ Endpoint not found")
            else:
                print(f"\nResponse:")
                print(response.text[:1000])

        except Exception as e:
            print(f"✗ Error: {e}")


if __name__ == "__main__":
    main()
