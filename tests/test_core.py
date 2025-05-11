from pantry.core import add_item, list_items, upcoming_items, _ensure_db, DB_PATH


def setup_module(_m):
    # fresh DB per run
    if DB_PATH.exists():
        DB_PATH.unlink()
    _ensure_db()


def test_add_and_list():
    add_item("Milk", "2025-05-20", 1)
    add_item("Eggs", "2025-05-10", 12)
    items = list_items()
    assert items[0]["name"] == "Eggs"
    assert items[1]["name"] == "Milk"


def test_upcoming():
    items = upcoming_items(400)
    assert any(it["name"] == "Milk" for it in items)

# placeholder for small refactor (no-op)
