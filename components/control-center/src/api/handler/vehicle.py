"""
Vehicle Endpoint implementation
"""
import json

from pydantic import ValidationError

from models.response import Response

from models.request import Request


def handle_request(method: str, path: str, body=None)  -> Response:
    """
    Handles the registration of vehicles like drones, boats, rovers, etc.
    :param method:
    :param body:
    :param headers:
    :return:
    """
    try:
        new_vehicle = Vehicle(**body)
    except ValidationError as e:
        print(e)

def register(body: str) -> tuple[int, dict[str,str]]:
    """
    Register a vehicle
    :param body: Vehicle sent identification information
    :return: Response
    """

    # TODO: check if vehicle is not yet registered -> register : return info message about being already registered
    # TODO: id must be unique
    pass
def get_vehicles(id: int) -> dict[str,str]:
    pass

def deregister(id: int) -> str:
    """
       Deregister a vehicle
       :param body: Vehicle sent identification information, id
       :return: Tuple of vehicle id, registration status
       """
    pass