import os
import socket
import json
import threading

from models.response import Response

from transport.http_parser import parse_raw_request

from api.router import route_request

HANDLERS = {} ## Enroll handlers for the router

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

    # handle incoming
    handle_http_request(client_socket, addr)



def handle_http_request(client_sock: socket, addr: str) :
    """
    Handling received HTTP request
    :param client_sock:
    :param addr:
    :return:
    """
    # receive bytes - read until end of headers
    recvd = b""
    try:
        # read until the end of the HTTP/1.1 headers
        while b"\r\n\r\n" not in recvd:
            chunk = client_sock.recv(4096) # 4096 buffer size for memory allocation
            if not chunk:
                return None # client closed the connection
            recvd += chunk

        header_bytes, separator, body_bytes = recvd.partition(b"\r\n\r\n")

        # Parse received bytes  from client -> Request instance as return value
        request = parse_raw_request(header_bytes.decode(), body_bytes)

        # Dispatch -> Response as return
        status_response, body_response = route_request(request)

        # Generate a response in bytes
        response_bytes = generate_bytes_response(response)

        # Send response to the client
        client_sock.sendall(response_bytes)

    except Exception as e:
        print(f"Error handling request from {addr}: {e}")

    finally:
        client_sock.close()


def generate_bytes_response(response: Response) -> bytes:
    """
    Generate a response to client`s POST request
    :return: bytes
    """
    status_response = response.status
    body_response = json.dumps(response.message).encode()

    reason = {200: "OK", 201: "Created", 404: "Not Found", 500: "Internal Server Error"}.get(status_response, "OK")

    response = (
            b"HTTP/1.1" + status_response.encode() +b"\r\n"
            b"content-type: application/json\r\n"
            b"Content-Length: " + str(len(body_response)).encode() + b"\r\n"  # use encode() to concatenate bytes with string
            b"Connection: close\r\n"
            b"\r\n"
            + body_response
    )

