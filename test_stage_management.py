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