"""
Metaculus API Client for The Unjournal
Handles authentication and API interactions with Metaculus.
"""

import os
import requests
from typing import Dict, List, Optional, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class MetaculusClient:
    """Client for interacting with the Metaculus API."""

    def __init__(self, api_token: Optional[str] = None):
        """
        Initialize the Metaculus client.

        Args:
            api_token: Metaculus API token. If not provided, reads from METACULUS_API_TOKEN env var.
        """
        self.api_token = api_token or os.getenv('METACULUS_API_TOKEN')
        if not self.api_token:
            raise ValueError("METACULUS_API_TOKEN must be provided or set in environment")

        self.base_url = "https://www.metaculus.com"
        self.api_base = f"{self.base_url}/api2"
        self.headers = {
            'Authorization': f'Token {self.api_token}',
            'Content-Type': 'application/json',
        }

    def _make_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """
        Make an authenticated request to the Metaculus API.

        Args:
            method: HTTP method (GET, POST, PUT, DELETE, etc.)
            endpoint: API endpoint (will be appended to api_base)
            **kwargs: Additional arguments to pass to requests

        Returns:
            Response object
        """
        url = f"{self.api_base}/{endpoint.lstrip('/')}"
        response = requests.request(
            method=method,
            url=url,
            headers=self.headers,
            **kwargs
        )
        return response

    def get_questions(self, **params) -> Dict[str, Any]:
        """
        Get questions from Metaculus.

        Args:
            **params: Query parameters (e.g., community, status, etc.)

        Returns:
            Dictionary with questions data
        """
        response = self._make_request('GET', 'questions/', params=params)
        response.raise_for_status()
        return response.json()

    def get_question(self, question_id: int) -> Dict[str, Any]:
        """
        Get a specific question by ID.

        Args:
            question_id: The question ID

        Returns:
            Dictionary with question data
        """
        response = self._make_request('GET', f'questions/{question_id}/')
        response.raise_for_status()
        return response.json()

    def explore_api(self) -> Dict[str, Any]:
        """
        Explore the API by checking the schema endpoint.

        Returns:
            API schema information if available
        """
        try:
            response = self._make_request('OPTIONS', '')
            return {
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'content': response.text[:1000] if response.text else None
            }
        except Exception as e:
            return {'error': str(e)}

    def create_question(self, question_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new question on Metaculus.

        Args:
            question_data: Dictionary containing question details

        Returns:
            Response data from the API
        """
        response = self._make_request('POST', 'questions/', json=question_data)

        # Return both success and error responses for debugging
        return {
            'status_code': response.status_code,
            'success': response.ok,
            'data': response.json() if response.ok else None,
            'error': response.text if not response.ok else None
        }

    def get_communities(self) -> Dict[str, Any]:
        """
        Get list of communities.

        Returns:
            Dictionary with communities data
        """
        try:
            response = self._make_request('GET', 'communities/')
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            return {'error': str(e), 'status_code': e.response.status_code}
