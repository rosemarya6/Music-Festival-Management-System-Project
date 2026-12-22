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