"""Generate raw HTTP response from HTTP request.
"""
import os
import json


class Request:
    _header: str
    _content_type: str
    _content_length: str
    _body: int

    def __init__(self, header: str, content_type: str, content_length: str, body) -> None:
        self._header = header
        self._content_type = content_type
        self._content_length = content_length
        self._body = body

