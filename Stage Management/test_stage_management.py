import stage_management

# Test for adding a valid stage
def test_add_valid_stage():
    stages = []

    result = stage_management.add_stage(
        stages,
        "Main Stage",
        5000,
        "North Field"
    )

    assert result["name"] == "Main Stage"
    assert result["capacity"] == 5000
    assert result["location"] == "North Field"
    assert len(stages) == 1
    
# Test for adding a stage with an empty name
def test_add_stage_with_empty_name():
    stages = []
    try:
        stage_management.add_stage(stages, "", 5000, "North Field")
    except ValueError as e:
        assert str(e) == "Stage name cannot be empty."
    else:
        assert False, "Expected ValueError for empty stage name"
        
# Test for adding a stage with a negative capacity
def test_add_stage_with_negative_capacity():
    stages = []
    try:
        stage_management.add_stage(stages, "Main Stage", -100, "North Field")
    except ValueError as e:
        assert str(e) == "Stage capacity must be a positive number."
    else:
        assert False, "Expected ValueError for negative stage capacity"

# Test for adding a stage with an empty location
def test_add_stage_with_empty_location():
    stages = []
    try:
        stage_management.add_stage(stages, "Main Stage", 5000, "")
    except ValueError as e:
        assert str(e) == "Stage location cannot be empty."
    else:
        assert False, "Expected ValueError for empty stage location"
        
# Test for adding a stage with a duplicate name
def test_add_stage_with_duplicate_name():
    stages = []
    stage_management.add_stage(
        stages, "Main Stage", 5000, "North Field"
    )

    try:
        stage_management.add_stage(
            stages, "Main Stage", 3000, "South Field"
        )
    except ValueError as e:
        assert str(e) == "Stage with name 'Main Stage' already exists."
    else:
        assert False, "Expected ValueError for duplicate stage name"

# Test for viewing an empty stages list
def test_view_stages_empty():
    stages = []
    assert stage_management.view_stages(stages) == []


# Test for viewing existing stages
def test_view_existing_stages():
    stages = [
        {"name": "Main Stage", "capacity": 5000, "location": "North Field"},
        {"name": "Side Stage", "capacity": 2000, "location": "South Field"}
    ]

    result = stage_management.view_stages(stages)

    assert len(result) == 2
    assert result[0]["name"] == "Main Stage"
    assert result[1]["name"] == "Side Stage"


# Test for returning a separate list
def test_view_stages_returns_copy():
    stages = [
        {"name": "Main Stage", "capacity": 5000, "location": "North Field"}
    ]

    result = stage_management.view_stages(stages)

    assert result == stages
    assert result is not stages
    
# Test for updating an existing stage
def test_update_existing_stage():
    stages = []

    stage_management.add_stage(
        stages, "Main Stage", 3000, "North Field"
    )

    result = stage_management.update_stage(
        stages, "Main Stage", 3000, "West Field"
    )

    assert result["name"] == "Main Stage"
    assert result["capacity"] == 3000
    assert result["location"] == "West Field"

    assert stages[0]["capacity"] == 3000
    assert stages[0]["location"] == "West Field"
    
# Test for updating a stage with invalid capacity
def test_update_stage_with_invalid_capacity():
    stages = []
    stage_management.add_stage(
        stages, "Main Stage", 50, "North Field"
    )

    try:
        stage_management.update_stage(
            stages, "Main Stage", -1, "East Field"
        )
    except ValueError as e:
        assert str(e) == "Stage capacity must be a positive number."
    else:
        assert False, "Expected ValueError for invalid capacity"


# Test for updating a stage with an invalid location
def test_update_stage_with_invalid_location():
    stages = []
    stage_management.add_stage(
        stages, "Main Stage", 50, "North Field"
    )

    try:
        stage_management.update_stage(
            stages, "Main Stage", 60, ""
        )
    except ValueError as e:
        assert str(e) == "Stage location cannot be empty."
    else:
        assert False, "Expected ValueError for invalid location"
        
# Test for deleting an existing stage
def test_delete_existing_stage():
    stages = []

    stage_management.add_stage(
        stages, "Main Stage", 5000, "North Field"
    )

    stage_management.add_stage(
        stages, "Side Stage", 2000, "South Field"
    )

    # Delete the Main Stage
    result = stage_management.delete_stage(stages, "Main Stage")

    # Verify successful deletion
    assert result is True

    remaining_stages = stage_management.view_stages(stages)

    assert len(remaining_stages) == 1
    assert remaining_stages[0]["name"] == "Side Stage"
    
# Test for updating a nonexistent stage
def test_update_nonexistent_stage():
    stages = []

    try:
        stage_management.update_stage(
            stages, "Nonexistent Stage", 3000, "West Field"
        )
    except ValueError as e:
        assert str(e) == "Stage with name 'Nonexistent Stage' does not exist."
    else:
        assert False, "Expected ValueError for updating a nonexistent stage"


# Test for updating a stage with an empty name
def test_update_stage_with_invalid_name():
    stages = []

    stage_management.add_stage(
        stages, "Main Stage", 5000, "North Field"
    )

    try:
        stage_management.update_stage(
            stages, "", 6000, "East Field"
        )
    except ValueError as e:
        assert str(e) == "Stage with name '' does not exist."
    else:
        assert False, "Expected ValueError for invalid stage name"
        
# Test for deleting a nonexistent stage
def test_delete_nonexistent_stage():
    stages = []

    try:
        stage_management.delete_stage(stages, "Nonexistent Stage")
    except ValueError as e:
        assert str(e) == "Stage with name 'Nonexistent Stage' does not exist."
    else:
        assert False, "Expected ValueError for deleting a nonexistent stage"