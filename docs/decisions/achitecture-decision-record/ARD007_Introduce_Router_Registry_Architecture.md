# ADR-007: Introduce Router and Registry Architecture

## Importance
optional

## Status
accepted

## Context
Currently, request handling logic is tightly coupled using conditional branching (if/else statement).
This approach does not scale and leads to 
- High coupling between routing logic and handlers
- Difficult extensibility
- Poor maintainability
- Repetitive conditional structures

## Decision:
We implement a **custom Router + Registry Architecture**.


## Router Responsibility
- Determine which request path/method combination is being processed
- Delegates execution to appropriate handler

## Registry Responsibility
- Stores mapping between routes (or events) and handlers
- Decouple router from concrete implementation
- Allows dynamic handler registration

This separation improves modularity and scalability.

## Consequences

Positive
- Clean separation of concerns
- Easy to add new endpoints without modifying router logic
- More modular and testable architecture
- Supports plug-in style extension

Negative
- Slight increase in architectural complexity
-Requires discipline in registration of handlers

## Alternatives considered
- Centralised if/else router
- Custom router -> registry system