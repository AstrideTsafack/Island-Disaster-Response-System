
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
from domain.route_registry import register_route
from api.handler import (vehicle, camera,
                        charging_station, incident,
                         sensor, map, unit, status, dashboard)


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

def register_routers(resources: list, prefixes: list[str]) -> None:
    """
    Register the endpoint handlers
    :param resources:
    :return: None
    """
    for i, resource in enumerate(resources) :
        prefix = prefixes[i]
        register_route(prefix, resource.handle_request)  # map ressource and handler


def main():

    """
    Main function

    1) Register route handlers
    2) Generate an island map either dynamic from a file or static if no file
    is specified.
    3) Serve the dashboard through HTTP-Server with data from sensors, and cameras

    :return: None
    """

    ## 1) Register all router handlers
    prefixes = ["/vehicle", "/camera", "/sensor", "/dashboard", "/charging_station", "/incident"]
    resources = [vehicle, camera, sensor, dashboard, charging_station, incident]
    register_routers(resources, prefixes)

    ## 2) Active listening for incoming Requests

    ##3) load_map

    serve()


if __name__ == "__main__":
   main()

   """
   Pipeline HTTP-Server: 4 Phases:
   
    1. Bytes empfangen    (Transport-Schicht: Socket lesen)
    2. Bytes parsen       (Transport-Schicht: HTTP-Format → Request-Objekt)
    3. Request dispatchen (API-Schicht: Routing, Handler aufrufen)
    4. Response senden    (Transport-Schicht: Response-Objekt → Bytes)
   """