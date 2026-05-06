"""Parses raw HTTP request bytes into a Request object
"""
import os
import socket
import json

from models.request import Request
from models.unit import Unit


def handle_incoming_request(header: str, body: bytes) -> Request:
    pass

def parse_raw_request(header: str, body: bytes) -> Request:
    """
    Parses raw HTTP request bytes into a Request object
    :param header:
    :param body:
    :return: Request Object
    """

    request = Request()
    header_items = header.split("/")
    request.method = header_items[0]

    if header_items[1] == "registration":
        request.action = header_items[1]

    elif header_items[1] == Unit.name:
        request.resource = header_items[1]

    request.body = body.decode()

    return request