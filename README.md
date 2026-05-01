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
├── control-centre/      ← Server, REST-API, Register, später RPC-Client
├── camera-person/       ← simuliert Personenerkennung
├── camera-route/        ← simuliert Routenerkennung
├── dashboard/           ← Streamlit, liest GET-Endpunkte + MQTT
├── sensor-gateway/      ← MQTT-Subscriber, normalisiert, generiert Alerts
├── sensor-supply/       ← misst Supply level in Prozent, publiziert auf MQTT
├── sensor-water/        ← misst Water-level(Pegelstand) in cm
├── vehicle-boat/        ← Boot, RPC-Server, MQTT
├── vehicle-drone/       ← Einsatzdrohne, RPC-Server, MQTT, Mutex
├── vehicle-rescue/      ← LKW-rescue, RPC-Server, MQTT, Mutex
├── vehicle-repair/      ← Rover-Repair, RPC-Server, MQTT, Mutex
├── vehicle-supply/      ← Rover-Supply, RPC-Server, MQTT, Mutex
├── charging-station/    ← Ladestation, MQTT-Status
└── warehouse/           ← Lager, MQTT-Bestand