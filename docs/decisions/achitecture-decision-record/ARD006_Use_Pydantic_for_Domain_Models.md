# ADR-006: Use Pydantic for Domain Models

## Importance
compulsory

## Status
accepted

## Context
the project currently parses raw HTTP requests manually and uses custom data structures ot represent request and 
response objects. As the system grows, this approach introduces several issues:
    - Weak validation of incoming data
    - Repeated boilerplate parsing logic
    - No enforcement of schema consistency
    - Header debugging due to invalid or partial objects
    - Increasing complexity in request handling logic

We need a consistent way to define and validate data structures across the application, especially for 
HTTP requests, handlers, and domain models.

## Decision:
We will adopt Pydantic as the primary mechanism for defining and validation domain and transport-layer models.

All request and response will be defined using BaseModel.

## Justification
Choose this approach since we are using API endpoints, external data that needed to be parsed
and we need JSON serialization
## Consequences

Positive
- Automatic data validation at runtime
- Clear and explicit schema definition
- Reduced manual parsing logic
- Easier debugging through validation errors
- Better maintainability and readability
- Safer handler inputs (guaranteed structure)

Negative
- Slight performance overhead due to validation
- Dependency on external library (Pydantic)
- Requires learning Pydantic conventions

## Alternatives considered
- Manual dataclasses ( rejected due to lack of validation)
- Custom parsing layer (rejected due to duplication and complexity)