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

## Business rules
Do not put business operations inside these model definitions.

Create a service/use-case layer that handles something like:
complete_sale()
record_stock_movement()

That's where we'll deal with:
* updating Product.quantity
* creating Sale
* creating SaleItems
* creating StockMovements
* validation
* database transactions
* rollback