"""
Check for OpenAPI schema and other API documentation.
"""

import sys
import json
import requests
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.api import MetaculusClient


def main():
    client = MetaculusClient()

    # Try to get OpenAPI schema
    schema_urls = [
        "https://www.metaculus.com/api/schema/",
        "https://www.metaculus.com/api2/schema/",
        "https://www.metaculus.com/static/openapi.yml",
        "https://www.metaculus.com/openapi.json",
    ]

    for url in schema_urls:
        print(f"\nTrying: {url}")
        try:
            response = requests.get(url, headers=client.headers, timeout=10)
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Found schema!")
                # Save to file
                schema_path = Path("data/openapi_schema.json")
                schema_path.write_text(response.text)
                print(f"Saved to: {schema_path}")

                # Try to parse and show endpoints
                try:
                    schema = response.json()
                    if 'paths' in schema:
                        print("\nAvailable endpoints:")
                        for path, methods in schema['paths'].items():
                            print(f"  {path}: {list(methods.keys())}")
                except:
                    print("(Not JSON format)")
                break
        except Exception as e:
            print(f"  Error: {e}")

    # Also try OPTIONS on the base API
    print("\n" + "="*80)
    print("Checking what's allowed on base endpoints...")
    print("="*80)

    test_endpoints = ["", "questions/", "posts/"]
    for endpoint in test_endpoints:
        try:
            response = client._make_request('OPTIONS', endpoint)
            allow_header = response.headers.get('Allow', 'Not specified')
            print(f"\n{endpoint or '(base)'}")
            print(f"  Allow: {allow_header}")
            print(f"  Status: {response.status_code}")
        except Exception as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
