# Database

AsyncSession은 request scope다. Repository는 flush까지만 수행하고 commit/rollback은 application transaction boundary가 담당한다. Schema 변경은 Alembic revision으로만 수행한다.
