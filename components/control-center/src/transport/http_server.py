import os
import socket
import json
import threading



def serve() -> None:
    # Create a listening socker - the server`s "phone line" that`s always on waiting for calls
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #server_socket.setdefaulttimeout(1)

    # 0.0.0.0 means listen on all available network interfaces and listens on port 8080
    server_socket.bind(('0.0.0.0', 8080))
    print("Listening on port 8080...")
    # 5 is the number of unaccepted connections that the system will allow before
    # refusing for new connections.
    server_socket.listen(5)

    while True:
        client_socket, addr = server_socket.accept() # blocks until connection
        # Thread-based paralellism to enable handling multiple clients
        threads = []
        thread = threading.Thread(
            target=handle_http_request,
            daemon=True,
            args=(client_socket, addr)
        )

        thread.start()
        threads.append(thread)
        print(threads)



def handle_http_request(client_sock: socket, addr: str) -> tuple[str, str, str, str]:
    recvd_data = b""
    try:
        # read until the end of the HTTP/1.1 headers
        while b"\r\n\r\n" not in recvd_data:
            chunk = client_sock.recv(4096) # 4096 buffer size for memory allocation
            if not chunk:
                return None # client closed the connection
            recvd_data += chunk

        print("Received HTTP request headers", recvd_data[:200])

        body = b"OK"

        response= (
                b"HTTP/1.1 200 OK\r\n"
                 b"content-type: application/json\r\n"
                 b"Content-Length: " + str(len(body)).encode() + b"\r\n" # use encode() to concatenate bytes with string
                b"Connection: close\r\n"                
                b"\r\n"
                + body
        )
        client_sock.sendall(response)

    except Exception as e:
        print(f"Error handling request from {addr}: {e}")

    finally:
        client_sock.close()


def handle_post_request(client_sock: socket, addr: str) -> tuple[str, str, str, str]:
    """
    Handle a POST request
    :param client_sock:
    :param addr:
    :return:
    """
def parse_request(raw):
    pass


def generate_response_post(request) -> bytes:
    """
    Generate a response to client`s POST request
    :return: json
    """
    pass

def generate_response_get(request) -> bytes:
    """
    Generate a response to client`s POST request
    :return: json
    """
    pass

def generate_response_get(request) -> bytes:
    """
    Generate a response to client`s POST request
    :return: json
    """
    pass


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