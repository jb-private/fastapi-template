# FastAPI Domain Template

FastAPI, SQLAlchemy async, PostgreSQL과 Alembic을 사용하는 domain-first API template이다.

```bash
uv sync
docker compose up -d db
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Docker image build, container run, health 확인을 한 번에 실행하려면:

```bash
./scripts/docker-run-health.sh
```

기본값은 image `fastapi-template:local`, container `fastapi-template`, host port `8000`이다. `IMAGE_NAME`, `CONTAINER_NAME`, `HOST_PORT`, `DATABASE_URL`, `HEALTH_RETRIES`, `HEALTH_INTERVAL_SECONDS` 환경변수로 재정의할 수 있다.

`GET /health`, `GET /ready`, `POST /api/v1/examples`, `GET /api/v1/examples/{id}`를 제공한다. 새 프로젝트에서는 package name, database credentials, example domain과 extension 설정을 변경한다.
