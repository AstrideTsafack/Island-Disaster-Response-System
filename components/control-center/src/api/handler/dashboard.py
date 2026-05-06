from models.response import Response

def handle_request(method: str, path: str, body=None) -> Response:
    return Response()


def generate_dashboard_response()-> str:
    return ("<DOCTYPE Html>"
            ""
            ""
            ""
    
        "")


def generate_dashboard_data() -> bytes:
    """

    :return:
    """

    # raw data from sensors or cameras or vehicles in dictionary object
    raw_data = {
        "n": "val"
    }
    # serialize the dict object: Object -> String( JSON)
    serialized_data = json.dumps(raw_data)

    # convert to bytes object to be able to transport over TCP
    bytes_data = serialized_data.encode()

    return bytes_data

