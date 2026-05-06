from typing import Callable
from models.request import Request
from domain.route_registry import HANDLERS


def route_request(prefix: str) -> Callable:
    """
    Routes incoming HTTP requests based on method and path
    to the corresponding API handler function.
    :param http_request:
    :return: tuple[int, dict]: HTTP status code and response body.
    """
   # path_parts = path.split("/") # get only path
    # ressource = path_parts[0] if len(path_parts) > 0 else None
   #  id = path_parts[1] if len(path_parts) > 1 else None
    handler = HANDLERS[prefix]

    return handler(resource)





