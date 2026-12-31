# Administrator & Operations Guide

## Role-Based Access
Admin endpoints (`/api/v1/admin/*`) require the `admin` role assigned in `user_roles`.

## Monitoring
- Health: `GET /api/v1/health`
- Metrics: `GET /api/v1/metrics`

## Production Deployment
```bash
docker compose -f infrastructure/docker/docker-compose.prod.yml up -d --build
```
