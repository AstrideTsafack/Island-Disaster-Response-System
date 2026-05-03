# ADR-001: Python als primäre Programmiersprache

## Status
accepted

## Context
Die Aufgabenstellung erlaubt jede Programmiersprache, auch 
Kombinationen. Es muss aber eine bewusste Wahl getroffen werden.

Optionen:
-Python: Stdlib-starke Socket- und JSON-Unterstützung
-C / C++: maximale Kontrolle über Speicher und Netzwerk-Stack;
    hohe Laufzeitperformance; kleine Container-Images möglich; 
    aber hoher Implmentierungsaufwand bei Standardthemen wie JSON-Parsing, 
    HTTP-Konstruktion, Thread Synchonisation
-Go: native Nebeläufigkeit, gute Container-Größen, aber für uns unbekannt und 
    wir verfügen keine Erfahrung dmit


## Decision:
Wir nutzen 3.12 für all Komponenten, da sie derzeit stabil und sicher ist

## Justification
-Sockers, JSON, HTreading direk in der Stdlib - perfekt für die native HTPP-Implementierung 
    in Aufgabe 1
-Ausgereifte gRPC-, MQTT- und Streamlit-Bibliotheken
-C/C++ wäre für die Performance-Optimierung sinnvoll gewesen, ist aber für ein primär
    kommunikationsorientiertes Praktikum unverhältnismäßig aufwendig - Standardaufgaben 
    wie HTTP-Header parsen oder JSON deserialisieren würden ein Vielfaches der 
    Codezeilen benötigen
-Beide Teammitglieder erfahren in Python - minimaler Einarbeitungsaufwand, mehr Zeit für die 
    eigentlichen Lernziele des Praktikums (Kommunikationsmechanismen, verteilte Algorithmen)
-Alle Komponenten in einer Sprache reduziert Kontextwechsel

## Consequences
+ Einheitlicher Stack üver alle Komponenten - gemeinsame Test-Frameworks, konsistente Logging-Pattern
+ Schnelle Implementierung von Aufgabe 1 trotz nativer Http-Pflicht
+ Lesbarerm wartbarer Code für die Abnahme
- Kein expliziter Multi-Sprachen-Beweis im Lieferumfrang
- Python-Container größer als äquivalente C++- oder Go-Bilds
- Höherer RAM-Bedarf pro Prozess durch den Python-Interpreter
  -> unkritisch bei der erwarteten Anzahl von Containern
