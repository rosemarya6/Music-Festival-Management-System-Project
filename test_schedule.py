import pytest
import Schedule_Composite_Code as app


@pytest.fixture(autouse=True)
def reset_data():
    """Reset application data before every test."""
    app.performers.clear()
    app.stages.clear()
    app.schedule.clear()
    app.next_performer_id = 1
    app.next_stage_id = 1
    app.next_schedule_id = 1


def provide_input(monkeypatch, answers):
    """Provide answers to input() calls."""
    answers = iter(answers)
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))


# ============================================================
# 1. PERFORMER MANAGEMENT
# ============================================================

def test_add_performer(monkeypatch, capsys):
    provide_input(monkeypatch, ["Artist One", "Rock", "artist@email.com"])
    app.add_performer()

    assert app.performers[1] == {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "artist@email.com"
    }
    assert app.next_performer_id == 2
    assert "Performer successfully added" in capsys.readouterr().out


def test_add_multiple_performers(monkeypatch):
    provide_input(monkeypatch, [
        "Artist One", "Rock", "one@email.com",
        "Artist Two", "Jazz", "two@email.com"
    ])

    app.add_performer()
    app.add_performer()

    assert len(app.performers) == 2
    assert app.performers[2]["name"] == "Artist Two"
    assert app.next_performer_id == 3


def test_view_performers(capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    app.view_performers()
    output = capsys.readouterr().out

    assert "Artist One" in output
    assert "Rock" in output
    assert "one@email.com" in output


def test_view_performers_when_empty(capsys):
    app.view_performers()
    assert "No performers available." in capsys.readouterr().out


def test_update_performer(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Old Name",
        "genre": "Rock",
        "contact": "old@email.com"
    }

    provide_input(monkeypatch, ["1", "New Name", "Jazz", "new@email.com"])
    app.update_performer()

    assert app.performers[1] == {
        "name": "New Name",
        "genre": "Jazz",
        "contact": "new@email.com"
    }
    assert "Performer updated successfully." in capsys.readouterr().out


def test_update_performer_keeps_existing_values(monkeypatch):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    provide_input(monkeypatch, ["1", "", "", ""])
    app.update_performer()

    assert app.performers[1] == {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }


def test_update_performer_rejects_non_numeric_id(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    provide_input(monkeypatch, ["abc"])
    app.update_performer()

    assert app.performers[1]["name"] == "Artist One"
    assert "Invalid input" in capsys.readouterr().out


def test_update_performer_rejects_missing_id(monkeypatch, capsys):
    provide_input(monkeypatch, ["99"])
    app.update_performer()

    assert "Performer not found." in capsys.readouterr().out


def test_delete_performer(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    provide_input(monkeypatch, ["1"])
    app.delete_performer()

    assert 1 not in app.performers
    assert "Performer deleted successfully." in capsys.readouterr().out


def test_delete_performer_rejects_non_numeric_id(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    provide_input(monkeypatch, ["abc"])
    app.delete_performer()

    assert 1 in app.performers
    assert "Invalid input" in capsys.readouterr().out


def test_cannot_delete_scheduled_performer(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    provide_input(monkeypatch, ["1"])
    app.delete_performer()

    assert 1 in app.performers
    assert "Cannot delete performer" in capsys.readouterr().out


# ============================================================
# 2. STAGE MANAGEMENT
# ============================================================

def test_add_stage(monkeypatch, capsys):
    provide_input(monkeypatch, ["Main Stage", "5000", "North Field"])
    app.add_stage()

    assert app.stages[1] == {
        "stage_name": "Main Stage",
        "capacity": 5000,
        "location": "North Field"
    }
    assert app.next_stage_id == 2
    assert "Stage successfully added" in capsys.readouterr().out


def test_add_stage_rejects_non_numeric_capacity(monkeypatch, capsys):
    provide_input(monkeypatch, ["Main Stage", "large"])
    app.add_stage()

    assert app.stages == {}
    assert "Invalid input" in capsys.readouterr().out


@pytest.mark.parametrize("capacity", ["0", "-10"])
def test_add_stage_rejects_non_positive_capacity(
    monkeypatch, capsys, capacity
):
    provide_input(monkeypatch, ["Main Stage", capacity])
    app.add_stage()

    assert app.stages == {}
    assert "Capacity must be greater than 0." in capsys.readouterr().out


def test_view_stages(capsys):
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 5000,
        "location": "North Field"
    }

    app.view_stages()
    output = capsys.readouterr().out

    assert "Main Stage" in output
    assert "5000" in output
    assert "North Field" in output


def test_view_stages_when_empty(capsys):
    app.view_stages()
    assert "No stages available." in capsys.readouterr().out


def test_update_stage(monkeypatch, capsys):
    app.stages[1] = {
        "stage_name": "Old Stage",
        "capacity": 1000,
        "location": "Old Area"
    }

    provide_input(monkeypatch, ["1", "New Stage", "2000", "New Area"])
    app.update_stage()

    assert app.stages[1] == {
        "stage_name": "New Stage",
        "capacity": 2000,
        "location": "New Area"
    }
    assert "Stage updated successfully." in capsys.readouterr().out


def test_update_stage_keeps_existing_values(monkeypatch):
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(monkeypatch, ["1", "", "", ""])
    app.update_stage()

    assert app.stages[1] == {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }


def test_update_stage_rejects_invalid_capacity(monkeypatch, capsys):
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(monkeypatch, ["1", "Changed Stage", "abc"])
    app.update_stage()

    assert app.stages[1]["stage_name"] == "Main Stage"
    assert "Invalid input" in capsys.readouterr().out


def test_delete_stage(monkeypatch, capsys):
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(monkeypatch, ["1"])
    app.delete_stage()

    assert 1 not in app.stages
    assert "Stage deleted successfully." in capsys.readouterr().out


def test_cannot_delete_scheduled_stage(monkeypatch, capsys):
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    provide_input(monkeypatch, ["1"])
    app.delete_stage()

    assert 1 in app.stages
    assert "Cannot delete stage" in capsys.readouterr().out


# ============================================================
# 3. SCHEDULING CONFLICT CHECKING
# ============================================================

def test_check_conflicts_when_no_conflict():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        2, 2, "2026-06-01", "10:00", "11:00"
    )

    assert conflicts == []


def test_check_conflicts_same_performer():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        1, 2, "2026-06-01", "10:30", "11:30"
    )

    assert "Performer is already booked." in conflicts


def test_check_conflicts_same_stage():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        2, 1, "2026-06-01", "10:30", "11:30"
    )

    assert "Stage is already occupied." in conflicts


def test_check_conflicts_both_performer_and_stage():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        1, 1, "2026-06-01", "10:30", "11:30"
    )

    assert "Performer is already booked." in conflicts
    assert "Stage is already occupied." in conflicts


def test_check_conflicts_different_date():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        1, 1, "2026-06-02", "10:30", "11:30"
    )

    assert conflicts == []


def test_check_conflicts_non_overlapping_boundary_times():
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    conflicts = app.check_conflicts(
        1, 1, "2026-06-01", "11:00", "12:00"
    )

    assert conflicts == []


def test_check_conflicts_end_before_start():
    conflicts = app.check_conflicts(
        1, 1, "2026-06-01", "12:00", "11:00"
    )

    assert conflicts == ["End time must be after start time."]


# ============================================================
# 4. ADDING AND VIEWING PERFORMANCES
# ============================================================

def test_add_performance_requires_performer(capsys):
    app.add_performance()
    assert "No performers available" in capsys.readouterr().out


def test_add_performance_requires_stage(capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }

    app.add_performance()
    assert "No stages available" in capsys.readouterr().out


def test_add_performance_rejects_invalid_ids(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(monkeypatch, ["abc", "1"])
    app.add_performance()

    assert app.schedule == {}
    assert "Invalid input" in capsys.readouterr().out


def test_add_performance_rejects_invalid_date(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(
        monkeypatch,
        ["1", "1", "not-a-date", "10:00", "11:00"]
    )
    app.add_performance()

    assert app.schedule == {}
    assert "Invalid date or time format" in capsys.readouterr().out


def test_add_performance_successfully(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }

    provide_input(
        monkeypatch,
        ["1", "1", "2026-06-01", "10:00", "11:00"]
    )
    app.add_performance()

    assert app.schedule[1] == {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }
    assert app.next_schedule_id == 2
    assert "Performance scheduled successfully." in capsys.readouterr().out


def test_view_schedule_when_empty(capsys):
    app.view_schedule()
    assert "No performances scheduled." in capsys.readouterr().out


def test_view_schedule_displays_performance(capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    app.view_schedule()
    output = capsys.readouterr().out

    assert "Artist One" in output
    assert "Main Stage" in output
    assert "2026-06-01" in output


# ============================================================
# 5. REMOVING PERFORMANCES
# ============================================================

def test_remove_performance(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    provide_input(monkeypatch, ["1"])
    app.remove_performance()

    assert 1 not in app.schedule
    assert "Performance removed successfully." in capsys.readouterr().out


def test_remove_performance_rejects_invalid_id(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }
    app.schedule[1] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    provide_input(monkeypatch, ["abc"])
    app.remove_performance()

    assert 1 in app.schedule
    assert "Invalid input" in capsys.readouterr().out


def test_remove_performance_rejects_missing_id(monkeypatch, capsys):
    app.performers[1] = {
        "name": "Artist One",
        "genre": "Rock",
        "contact": "one@email.com"
    }
    app.stages[1] = {
        "stage_name": "Main Stage",
        "capacity": 1000,
        "location": "North Field"
    }
    app.schedule[99] = {
        "performer_id": 1,
        "stage_id": 1,
        "date": "2026-06-01",
        "start_time": "10:00",
        "end_time": "11:00"
    }

    provide_input(monkeypatch, ["1"])
    app.remove_performance()

    assert 99 in app.schedule
    assert "Schedule ID not found." in capsys.readouterr().out