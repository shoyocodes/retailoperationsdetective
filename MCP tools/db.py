import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASES = {
    "sales": BASE_DIR / "databases" / "sales.db",
    "inventory": BASE_DIR / "databases" / "inventory.db",
    "returns": BASE_DIR / "databases" / "return.db",
    "customers": BASE_DIR / "databases" / "customers.db",
    "promotions": BASE_DIR / "databases" / "promotions.db",
    "suppliers": BASE_DIR / "databases" / "supplier.db",
    "orchestrator": BASE_DIR / "databases" / "orchestrator.db",
}


def get_connection(db_name):
    return sqlite3.connect(DATABASES[db_name])