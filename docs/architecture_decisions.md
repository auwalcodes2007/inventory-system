# Architecture Decisions

## Database

Development:
SQLite

Production:
PostgreSQL

Reason:
SQLite minimizes setup while learning and developing.
PostgreSQL will be used for production because of stronger
type enforcement, concurrency, scalability and production features.


## Money

Use Decimal in Python + Numeric in SQLAlchemy.

Do not use float for financial values.


## Architecture

Feature-based architecture with Flask Blueprints.

Models are separated from feature/business logic.