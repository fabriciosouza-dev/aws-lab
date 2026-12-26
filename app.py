import logging
import os

import psycopg
from flask import Flask, jsonify

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
log = logging.getLogger("aws-lab")

app = Flask(__name__)

GREETING = os.getenv("GREETING", "Olá, AWS!")
DATABASE_URL = os.getenv("DATABASE_URL")

CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS visits (
    id INTEGER PRIMARY KEY,
    total BIGINT NOT NULL DEFAULT 0
)
"""

# Incrementa de forma atômica e devolve o novo valor.
INCREMENT = """
INSERT INTO visits (id, total) VALUES (1, 1)
ON CONFLICT (id) DO UPDATE SET total = visits.total + 1
RETURNING total
"""


def connect():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL não definida")
    return psycopg.connect(DATABASE_URL, connect_timeout=3)


def count_visit():
    with connect() as conn:
        conn.execute(CREATE_TABLE)
        row = conn.execute(INCREMENT).fetchone()
        return row[0]


@app.get("/")
def index():
    try:
        total = count_visit()
    except Exception:
        log.exception("falha ao acessar o banco")
        return (
            f"<h1>{GREETING}</h1><p>Banco indisponível.</p>",
            503,
        )
    return f"<h1>{GREETING}</h1><p>Visitas: {total}</p>"


@app.get("/health")
def health():
    """Liveness: não toca no banco, para o ALB não derrubar o app se o banco oscilar."""
    return jsonify(status="ok")


@app.get("/ready")
def ready():
    """Readiness: confirma que o banco responde."""
    try:
        with connect() as conn:
            conn.execute("SELECT 1")
    except Exception:
        log.exception("banco não está pronto")
        return jsonify(status="db_unavailable"), 503
    return jsonify(status="ready")
