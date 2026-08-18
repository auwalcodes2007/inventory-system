# Concepts

## Application Factory

A function that creates and configures a Flask application.

Why:
- testing
- multiple configurations
- avoids one giant global app
- makes extensions easier to manage

Pattern:

create_app()
    ↓
create Flask app
    ↓
load config
    ↓
initialize extensions
    ↓
register blueprints
    ↓
return app


## Flask Extensions

Create extension objects independently:

db = SQLAlchemy()

Then attach them to the application:

db.init_app(app)

Why:
The extension doesn't need to know about the application when imported.


## Database Constraints

NOT NULL
→ value must exist

UNIQUE
→ duplicate values aren't allowed

CHECK
→ database enforces a business rule

PRIMARY KEY
→ uniquely identifies a row

FOREIGN KEY
→ connects a row to another table


## Migration

A migration describes a change to the database schema.

Model
    ↓
Alembic migration
    ↓
Database schema


## Foreign key
Actually establishes the database-level connection.

relationship()

Gives SQLAlchemy/Python a convenient way to navigate that connection.


## Database Design
Current state belongs to the entity; historical facts belong to the transaction record.


## The ACID Rules
Atomicity: All steps happen or none do. It is all or nothing.
Consistency: Data stays valid and follows all rules. It never breaks.Isolation: Concurrent transactions do not mess with each other. They act alone.Durability: Saved data stays safe even if the power die


## Database constraints ≠ application validation.
The database constraint doesn't magically stop users from inputting wrong values, it only prevents the database from committing an invalid final state.
So if a user tries to input a wrong value, the application should ideally catch that before trying to commit
That's a validation/business-rule layer issue


## Why we import into models/__init__.py
During python execution, the individual files like user.py, product.py, etc. aren't executed. 

If nothing imports product.py for example, Python may never execute that module during application startup. Therefore SQLAlchemy/Alembic may not know that Product exists when it examines the metadata.

Thus we need to import them which causes the Product model to be registered with SQLAlchemy's metadata. In simple terms, They are primarily so the model modules are loaded and registered.


## Architectural distinction
* Database constraint: protects data integrity no matter where the data comes from.

* Service/application validation: gives us better business-level error handling and user-facing messages.