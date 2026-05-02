
"""
Control Center (Leitstelle) as Main control unit.
Manueller HTTP-Server über TCP-Sockets, ohne externe HTTP-Frameworks.
"""
import socket
import threading
import json
import os
import uuid
from datetime import datetime
from transport.http_server import serve


def load_map(map_file: str) -> list:
    """
    Extract the island map from a map file and as a grid
    :param map_file: path to map file
    :return: list of island maps characters
    """
    with open(map_file, "r", encoding="UTF-8") as f:
        grid = [
            [char for char in row]
            for row in f.read().split("\n")
        ]

    return grid



def main():

    """
    Main function

    1) Generates an island map either dynamic from a file or static if no file
    is specified.

    2) Serve the dashboard through HTTP-Server with data from sensors, and cameras
    :return:
    """
    # Alternatively, if the key is MANDATORY, this will raise an error if it's missing
    map = os.getenv("MAP_FILE", "map.txt")
    print("Generating island map...", map)
    if os.path.exists(map):
        island_map = load_map(map)
    else:
        print("no file specified")
        island_map = None

    print("Generating island map...", len(island_map))

    ## 2) Active listening for incoming Requests

    serve()

def send_dashboard_content() -> None:
    return {}

if __name__ == "__main__":
   main()