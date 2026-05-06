HANDLERS = {}

def register_route(path: str, handler: Callable) -> None:
    HANDLERS[path] = handler


def get_route(path: str) -> Callable:
    return HANDLERS[path]