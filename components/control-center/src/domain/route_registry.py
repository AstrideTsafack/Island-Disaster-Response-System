from typing import Callable

HANDLERS = {}

def register_route(prefix: str, handler: Callable) -> None:
    HANDLERS[prefix] = handler


def get_route(prefix: str) -> Callable:
    handler = HANDLERS[prefix]
    return handler