
import sys
from pathlib import Path

import pytest


PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

performer = __import__("performer")


# Reset performer data before every test
@pytest.fixture(autouse=True)
def reset_data():
    performer.performers.clear()
    performer.next_id = 1


# TEST 1: Add a performer
def test_add_performer(monkeypatch, capsys):
    inputs = iter(["Coldplay", "Rock", "coldplay@email.com"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    performer.add_performer()

    assert len(performer.performers) == 1
    assert performer.performers[1]["name"] == "Coldplay"
    assert performer.performers[1]["genre"] == "Rock"
    assert performer.performers[1]["contact"] == "coldplay@email.com"
    assert performer.next_id == 2

    output = capsys.readouterr()
    assert "added successfully" in output.out


# TEST 2: Add multiple performers
def test_add_multiple_performers(monkeypatch):
    inputs = iter([
        "Coldplay", "Rock", "coldplay@email.com",
        "Drake", "Hip Hop", "drake@email.com"
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    performer.add_performer()
    performer.add_performer()

    assert len(performer.performers) == 2
    assert performer.performers[1]["name"] == "Coldplay"
    assert performer.performers[2]["name"] == "Drake"


# TEST 3: View performers
def test_view_performers(capsys):
    performer.performers[1] = {
        "name": "Coldplay",
        "genre": "Rock",
        "contact": "coldplay@email.com"
    }

    performer.view_performers()

    output = capsys.readouterr()

    assert "Coldplay" in output.out
    assert "Rock" in output.out
    assert "coldplay@email.com" in output.out


# TEST 4: View when no performers exist
def test_view_empty_performers(capsys):
    performer.view_performers()

    output = capsys.readouterr()

    assert "No performers currently stored." in output.out


# TEST 5: Update a performer
def test_update_performer(monkeypatch):
    performer.performers[1] = {
        "name": "Coldplay",
        "genre": "Rock",
        "contact": "old@email.com"
    }

    inputs = iter(["1", "Coldplay Updated", "Pop", "new@email.com"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    performer.update_performer()

    assert performer.performers[1]["name"] == "Coldplay Updated"
    assert performer.performers[1]["genre"] == "Pop"
    assert performer.performers[1]["contact"] == "new@email.com"


# TEST 6: Keep existing details when updating
def test_update_keep_existing(monkeypatch):
    performer.performers[1] = {
        "name": "Coldplay",
        "genre": "Rock",
        "contact": "coldplay@email.com"
    }

    inputs = iter(["1", "", "", ""])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    performer.update_performer()

    assert performer.performers[1]["name"] == "Coldplay"
    assert performer.performers[1]["genre"] == "Rock"
    assert performer.performers[1]["contact"] == "coldplay@email.com"


# TEST 7: Update with invalid ID
def test_update_invalid_id(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "abc")

    performer.update_performer()

    output = capsys.readouterr()
    assert "Please enter a valid ID." in output.out


# TEST 8: Update performer that does not exist
def test_update_missing_performer(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "99")

    performer.update_performer()

    output = capsys.readouterr()
    assert "Performer not found." in output.out


# TEST 9: Delete a performer
def test_delete_performer(monkeypatch, capsys):
    performer.performers[1] = {
        "name": "Coldplay",
        "genre": "Rock",
        "contact": "coldplay@email.com"
    }

    monkeypatch.setattr("builtins.input", lambda _: "1")

    performer.delete_performer()

    assert len(performer.performers) == 0

    output = capsys.readouterr()
    assert "deleted successfully" in output.out


# TEST 10: Delete performer that does not exist
def test_delete_missing_performer(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "99")

    performer.delete_performer()

    output = capsys.readouterr()
    assert "Performer not found." in output.out


# TEST 11: Delete with invalid ID
def test_delete_invalid_id(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "abc")

    performer.delete_performer()

    output = capsys.readouterr()
    assert "Please enter a valid ID." in output.out
