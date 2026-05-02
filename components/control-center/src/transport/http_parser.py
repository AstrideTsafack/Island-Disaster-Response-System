"""Parses raw HTTP request bytes into a Request object
"""
import os
import socket
import json

from __future__ import annotations

from dataclasses import dataclass

@dataclass
class Request:
    _method: str
    _url: str
    _path: str
    _host: str
    _port: int

    def __init__(self, method: str, url: str, path: str, host: str, port: str) -> None:
        self._method = method
        self._url = url
        self._path = path
        self._host = host
        self._port = port





def parse_get_request(request: str) -> None:
    pass

def parse_post_request(request: str) -> None:
   pass

def parse_update_request(request: str) -> None:
    pass

def parse_put_request(request: str) -> None:
    pass