from handler.camera import register_camera

def route_request(method: str, path: str, body:str) -> tuple[int, dict]:
    """
    Routes incoming HTTP requests based on method and path
    to the corresponding API handler function.
    :param method:
    :param path:
    :param body:
    :return: tuple[int, dict]: HTTP status code and response body.
    """
    path_parts = path.split("/") # get only path
    ressource = path_parts[0] if len(path_parts) > 0 else None
    id = path_parts[1] if len(path_parts) > 1 else None


    if path == "vehicle":
        return register_vehicle(method, body, id)

    if path == "/drone":
        return register_drone(method, body)

    if path == "/camera":
        return register_drone(method, body)

    if path == "/sensor":
        return register_sensor(method, body)



