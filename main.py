
# Ambulance Dispatch System - Main Logic

# Store ambulance information
ambulances = [
    {"id": 1, "x": 2, "y": 3, "status": "Available"},
    {"id": 2, "x": 8, "y": 5, "status": "Available"},
    {"id": 3, "x": 5, "y": 9, "status": "Available"}
]

# Store emergency requests
requests = []
patient_id = 1


# Register a new patient
def register_patient(name, location, x, y, priority):
    global patient_id

    patient = {
        "id": patient_id,
        "name": name,
        "location": location,
        "x": x,
        "y": y,
        "priority": priority
    }

    requests.append(patient)
    patient_id += 1

    return "Emergency registered successfully!"


# Find and assign the nearest ambulance
def dispatch_ambulance():

    if not requests:
        return "No pending requests!"

    # Give priority to critical emergencies
    priority_order = {
        "Critical": 3,
        "Moderate": 2,
        "Low": 1
    }

    requests.so
    rt(
        key=lambda p: priority_order[p["priority"]],
        reverse=True
    )

    patient = requests[0]

    nearest = None
    min_distance = float("inf")

    # Find the nearest available ambulance
    for ambulance in ambulances:

        if ambulance["status"] == "Available":

            distance = (
                (ambulance["x"] - patient["x"]) ** 2 +
                (ambulance["y"] - patient["y"]) ** 2
            )

            if distance < min_distance:
                min_distance = distance
                nearest = ambulance

    if nearest is None:
        return "No ambulance available!"

    # Assign ambulance to patient
    nearest["status"] = "Dispatched"
    nearest["x"] = patient["x"]
    nearest["y"] = patient["y"]

    requests.pop(0)

    return (
        f"Ambulance {nearest['id']} assigned successfully!\n"
        f"Patient: {patient['name']}\n"
        f"Emergency: {patient['priority']}"
    )


# Complete ambulance trip
def complete_trip(ambulance_id):

    for ambulance in ambulances:
 
        if ambulance["id"] == ambulance_id:

            if ambulance["status"] == "Dispatched":
                ambulance["status"] = "Available"
                return "Trip completed successfully!"

            return "Ambulance is already available!"

    return "Invalid ambulance ID!"


# Return ambulance information
def get_ambulances():
    return ambulances


# Return pending emergency requests
def get_requests():
    return requests
