import atexit
from contextlib import contextmanager
from pgvector.psycopg import register_vector
from psycopg import Connection
from psycopg_pool import ConnectionPool

from app.config import get_settings

_pool: ConnectionPool | None = None

def _configure(conn:Connection) -> None:
    register_vector(conn)

def get_pool() -> ConnectionPool:
    global _pool
    if _pool is None:
        s = get_settings()
        with Connection.connect(s.database_url, autocommit=True) as c:
            c.execute("CREATE EXTENSION IF NOT EXISTS vector")
        _pool = ConnectionPool(s.database_url, min_size=1, max_size=10, configure=_configure, open=True)
        atexit.register(close_pool)
    return _pool

@contextmanager
def connection():
    """Unit of work: commits on success, rolls back on error."""
    with get_pool().connection() as conn:
        yield conn


def close_pool() -> None:
    global _pool
    if _pool is not None:
        _pool.close()
        _pool = None