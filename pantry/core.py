from __future__ import annotations
import json
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Any


DB_DIR = Path("data")
DB_PATH = DB_DIR / "pantry.json"


def _ensure_db():
    DB_DIR.mkdir(parents=True, exist_ok=True)
    if not DB_PATH.exists():
        DB_PATH.write_text("[]", encoding="utf-8")


def _read_db() -> List[Dict[str, Any]]:
    _ensure_db()
    return json.loads(DB_PATH.read_text(encoding="utf-8"))


def _write_db(items: List[Dict[str, Any]]):
    DB_PATH.write_text(json.dumps(items, indent=2, ensure_ascii=False), encoding="utf-8")


def add_item(name: str, expiry: str, qty: float = 1.0):
    try:
        expiry_date = datetime.strptime(expiry, "%Y-%m-%d").date()
    except ValueError:
        raise SystemExit("Invalid expiry format, expected format YYYY-MM-DD")

    items = _read_db()
    items.append({
        "name": name,
        "expiry": expiry_date.isoformat(),
        "qty": qty,
    })
    _write_db(items)


def list_items() -> List[Dict[str, Any]]:
    return sorted(_read_db(), key=lambda x: x["expiry"])  # ISO date sort


def upcoming_items(days: int) -> List[Dict[str, Any]]:
    now = datetime.now().date()
    cutoff = now + timedelta(days=days)
    return [it for it in list_items() if now <= datetime.strptime(it["expiry"], "%Y-%m-%d").date() <= cutoff]

