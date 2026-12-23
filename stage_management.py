def add_stage(stages, name, capacity, location):
    # Validate stage name
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Stage name cannot be empty.")

    # Validate stage capacity
    if not isinstance(capacity, (int, float)) or capacity <= 0:
        raise ValueError("Stage capacity must be a positive number.")

    # Validate stage location
    if not isinstance(location, str) or not location.strip():
        raise ValueError("Stage location cannot be empty.")

    # Check for duplicate stage names
    for stage in stages:
        if stage["name"] == name:
            raise ValueError(f"Stage with name '{name}' already exists.")

    # Create a new stage record
    new_stage = {
        "name": name,
        "capacity": capacity,
        "location": location
    }

    # Store the new stage in the stages list
    stages.append(new_stage)
    return new_stage

def view_stages(stages):
    # Return a copy of the stages list
    return list(stages)

def update_stage(stages, name, new_capacity, new_location):
    # Validate the new capacity
    if not isinstance(new_capacity, (int, float)) or new_capacity <= 0:
        raise ValueError("Stage capacity must be a positive number.")

    # Validate the new location
    if not isinstance(new_location, str) or not new_location.strip():
        raise ValueError("Stage location cannot be empty.")

    # Find the stage by name
    for stage in stages:
        if stage["name"] == name:
            # Update the stage's capacity and location
            stage["capacity"] = new_capacity
            stage["location"] = new_location
            return stage

    # Raise an error if the stage does not exist
    raise ValueError(f"Stage with name '{name}' does not exist.")


def delete_stage(stages, name):
    # Find the stage by name and remove it from the list
    for i, stage in enumerate(stages):
        if stage["name"] == name:
            del stages[i]
            return True

    # Raise an error if the stage does not exist
    raise ValueError(f"Stage with name '{name}' does not exist.")