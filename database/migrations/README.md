# Database Migrations

This directory holds Alembic migration scripts for the PostgreSQL database.

## Common Commands

```bash
# Create a new migration
alembic revision --autogenerate -m "describe_change"

# Apply migrations
alembic upgrade head
```
