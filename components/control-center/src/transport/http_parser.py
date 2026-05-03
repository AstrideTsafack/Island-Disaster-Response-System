"""Parses raw HTTP request bytes into a Request object
"""
import os
import socket
import json


def handle_incoming_request(method: str, header: str, body: json) -> Request: