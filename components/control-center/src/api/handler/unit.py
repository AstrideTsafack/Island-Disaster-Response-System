"""
Unit Endpoint implementation
"""

from models.response import Response


def handle_request(method: str, path: str, body=None) -> Response :
    pas