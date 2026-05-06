import json
from models.response import Response

def handle_vehicle(method: str, body: json, id=None) -> Response:
    """
    Handles the registration of vehicles like drones, .
    :param method:
    :param body:
    :param headers:
    :return:
    """
    pass

def register_vehicle(body: str) -> tuple[int, dict[str,str]]:
    pass