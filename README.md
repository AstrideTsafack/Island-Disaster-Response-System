# island-disaster-response-system
Praktikum Verteilte Systeme, Hochschule Darmstadt Bearbeitungszeitram: Ein Semester

Dieses Repository enthält ein verteiltes System zur Koordination eines Katastropheneinsatzes
auf einer fiktiven Nordseeinsel. 

Nach einer Strumflut müssen Rettungs-, Reparatur-, und Versorgunsfahrzeuge eingesetzt werden.
Stationäre Sensoren und Kameras melden Vorfälle, eine Leitstelle(control-center) vergibt Einsätze,
ein Dashboard zeigt die aktuelle Lage. 

Im Mittelpunkt stehen heterogene Datenquellen, unterschiedliche Fahrzeugrol-
len und knappe Infrastruktur. Drohnen und Rover sind batteriebetrieben und müssen sich 
um knappe Ressourcen(Ladestationen) koordinieren.

Einsätze entstehen direkt aus Sensorwerten, z. B. aus Pegelständen,
Personenerkennung, Strukturwerten oder Lagerbeständen.


Architektur

Das System besteht aus mehrehren unabhängigen Containern, die über unterschiedliche Kommunikationsmechanismen
interagieren. Jede Komponente läuft in einem eigenen Container -- eine Zusammenfassung mehrerer
Teilprozesse in einem Container ist nicht zulässig. 

## Getting started

## Project klonen
```
$git clone https://code.fbi.h-da.de/stvidaqui/island-response-system.git
```

Komponente Übersicht
components/
    ├── control-centre/      ← Server, REST-API, Register, later RPC-Client
    ├── camera-person/       ← simulates person detection
    ├── camera-route/        ← simulates person detection
    ├── charging-station-1/  ← Charging station 1, MQTT-Status
    ├── charging-station-2/  ← Charging station 2, MQTT-Status
    ├── dashboard/           ← Streamlit, read GET-Endpunkte + Browser content generation (incase allowed)
    ├── dashboard-raw/       ← No Streamlit, read GET-Endpunkte + Browser content generation (if streamlit not allowed)
    ├── sensor-gateway/      ← MQTT-Subscriber, normalize, generate alerts
    ├── sensor-supply/       ← measure Supply level in percentage, publishes to MQTT
    ├── sensor-water-1/      ← measure Water-level(Pegelstand) in cm
    ├── sensor-water-2/      ← measure Water-level(Pegelstand) in cm
    ├── vehicle-boat/        ← Boat, RPC-Server, MQTT
    ├── vehicle-drone/       ← Drone, RPC-Server, MQTT, Mutex
    ├── vehicle-rescue/      ← LKW-rescue, RPC-Server, MQTT, Mutex
    ├── vehicle-repair/      ← Rover-Repair, RPC-Server, MQTT, Mutex
    ├── vehicle-supply/      ← Rover-Supply, RPC-Server, MQTT, Mutex
 
config/
data/
docs/     
     ├── decisions/      ← Architecture Decision Record
infra/
log/
test/
.env
.gitignore
docker-compose.yaml
Makefile
README.md


## Start Docker Engine/ Docker Desktop

## Start the build of images and run the containers
$ make up

## Stop containers (Without removing containers)
$ make stop

## Stop and remove containers
$ make down

## Build and run single service
$ docker compose up --build <service-name>

## Show docker compose logs (shows if container is build and running correctly)
docker compose logs <service-name>

## Manually Test control-center container from dashboard
docker compose exec dashboard curl -v http://control-center:8080/

## Test control-center from local host
curl -v http://localhost:8080/  ## control-center


## Manually Test dashboard  container from dashboard control-center
docker compose exec control-center curl -v http://dashboard:8501/
docker compose exec control-center curl -v http://dashboard-raw:3000/

## Test dashboard from local host
curl -v http://localhost:8501/  ## dashboard with Streamlit