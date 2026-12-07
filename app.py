
import json
import os
from datetime import datetime

from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

# Store the data file in the same directory as this script.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "courses.json")

VALID_STATUSES = ["Not Started", "In Progress", "Completed"]

def initialize_data_file():
    """Create the course data file if it does not exist."""
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as file:
            json.dump([], file, indent=4)


def load_courses():
    """Load courses from the JSON file."""
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_courses(courses):
    """Save courses to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(courses, file, indent=4)


def generate_new_id(courses):
    """Generate a unique ID for a new course."""
    if not courses:
        return 1

    return max(course["id"] for course in courses) + 1


def validate_course_data(data, partial=False):
    """Validate course information before saving it."""
    required_fields = ["name", "description", "target_date", "status"]
    allowed_fields = required_fields

    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    if not partial:
        for field in required_fields:
            if field not in data:
                return f"Missing required field: {field}"

    for field in data:
        if field not in allowed_fields:
            return f"Unexpected field: {field}"

    for field in ["name", "description", "status"]:
        if field in data:
            if not isinstance(data[field], str) or not data[field].strip():
                return f"{field} must be a non-empty string."

    if "status" in data and data["status"] not in VALID_STATUSES:
        return "Invalid status. Choose Not Started, In Progress, or Completed."

    if "target_date" in data:
        if not isinstance(data["target_date"], str):
            return "target_date must be a date in YYYY-MM-DD format."

        try:
            datetime.strptime(data["target_date"], "%Y-%m-%d")
        except ValueError:
            return "target_date must use YYYY-MM-DD format."

    return None


@app.route("/")
def home():
    """Display the CodeCraftHub frontend."""
    return render_template("index.html")


@app.route("/api/courses", methods=["POST"])
def create_course():
    """Create a new course."""
    data = request.get_json(silent=True)

    error = validate_course_data(data)
    if error:
        return jsonify({"error": error}), 400

    courses = load_courses()

    new_course = {
        "id": generate_new_id(courses),
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().isoformat()
    }

    courses.append(new_course)
    save_courses(courses)

    return jsonify(new_course), 201


@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Retrieve all courses."""
    return jsonify(load_courses()), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Retrieve a specific course."""
    courses = load_courses()

    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )

    if course is None:
        return jsonify({"error": "Course not found."}), 404

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """Update an existing course."""
    data = request.get_json(silent=True)

    error = validate_course_data(data, partial=True)
    if error:
        return jsonify({"error": error}), 400

    if not data:
        return jsonify({"error": "No update information provided."}), 400

    courses = load_courses()

    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )

    if course is None:
        return jsonify({"error": "Course not found."}), 404

    for field in data:
        course[field] = data[field].strip() if isinstance(data[field], str) else data[field]

    save_courses(courses)

    return jsonify(course), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """Delete an existing course."""
    courses = load_courses()

    course = next(
        (course for course in courses if course["id"] == course_id),
        None
    )

    if course is None:
        return jsonify({"error": "Course not found."}), 404

    courses.remove(course)
    save_courses(courses)

    return jsonify({"message": "Course deleted successfully."}), 200


initialize_data_file()


if __name__ == "__main__":
    app.run(debug=True)

