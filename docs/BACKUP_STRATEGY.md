# Database Backup & Restore Strategy

## Automated Daily Backups
```bash
pg_dump -U postgres -F c -b -v -f "backup_$(date +%Y%m%d).dump" resume_analyzer
```

## Restore Procedure
```bash
pg_restore -U postgres -d resume_analyzer -v backup_YYYYMMDD.dump
```
