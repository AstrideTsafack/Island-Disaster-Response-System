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
