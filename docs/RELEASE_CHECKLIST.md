# Production Release Checklist

- [ ] Set strong `SECRET_KEY` and `POSTGRES_PASSWORD` in `.env`
- [ ] Run `alembic upgrade head` and apply `database/migrations/indexes.sql`
- [ ] Verify `pytest -v` passes
- [ ] Verify `npm test` and `npm run build` pass
- [ ] Confirm `/api/v1/health` returns `healthy`
- [ ] Configure automated PostgreSQL backups (`docs/BACKUP_STRATEGY.md`)
