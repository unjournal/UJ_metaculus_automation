"""
Script to explore the Metaculus API and understand available endpoints.
"""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.api import MetaculusClient


def main():
    print("=" * 60)
    print("Metaculus API Explorer")
    print("=" * 60)

    # Initialize client
    try:
        client = MetaculusClient()
        print("✓ Client initialized successfully\n")
    except ValueError as e:
        print(f"✗ Error: {e}")
        print("\nPlease set METACULUS_API_TOKEN in your .env file")
        return

    # Test 1: Get questions from the Unjournal community
    print("\n1. Fetching questions from Unjournal community...")
    print("-" * 60)
    try:
        questions = client.get_questions(community='unjournal', limit=5)
        print(f"✓ Found {questions.get('count', 0)} questions")
        if questions.get('results'):
            print("\nFirst question:")
            q = questions['results'][0]
            print(f"  - ID: {q.get('id')}")
            print(f"  - Title: {q.get('title', 'N/A')[:80]}")
            print(f"  - Type: {q.get('type')}")
            print(f"  - URL: https://www.metaculus.com/questions/{q.get('id')}/")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 2: Explore API structure
    print("\n\n2. Exploring API structure...")
    print("-" * 60)
    try:
        api_info = client.explore_api()
        print(f"Status Code: {api_info.get('status_code')}")
        if api_info.get('headers'):
            print(f"Allow header: {api_info['headers'].get('Allow', 'N/A')}")
    except Exception as e:
        print(f"✗ Error: {e}")

    # Test 3: Try to get communities
    print("\n\n3. Fetching communities...")
    print("-" * 60)
    try:
        communities = client.get_communities()
        if isinstance(communities, dict) and 'error' not in communities:
            print(f"✓ Found {communities.get('count', len(communities))} communities")
            if communities.get('results'):
                for comm in communities['results'][:3]:
                    print(f"  - {comm.get('name', 'N/A')}: {comm.get('slug', 'N/A')}")
        else:
            print(f"Response: {json.dumps(communities, indent=2)}")
    except Exception as e:
        print(f"✗ Error: {e}")

    print("\n" + "=" * 60)
    print("Exploration complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
