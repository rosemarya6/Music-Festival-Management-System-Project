def add_stage(stages, name, capacity, location):
    new_stage = {
        "name": name,
        "capacity": capacity,
        "location": location
    }

    stages.append(new_stage)
    return new_stage


def view_stages(stages):
    pass


def update_stage(stages, name, new_capacity, new_location):
    pass


def delete_stage(stages, name):
    pass