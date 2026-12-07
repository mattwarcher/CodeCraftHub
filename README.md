# CodeCraftHub

A lightweight course management application built with **Python, Flask, JavaScript, HTML, and CSS**. CodeCraftHub provides a web-based interface for creating, viewing, updating, and deleting courses through a RESTful API.

The project demonstrates practical backend development, REST API design, JSON-based data persistence, frontend integration, and input validation.

## Features

- **Course management:** Create, view, edit, and delete courses.
- **RESTful API:** Flask-powered endpoints for course operations.
- **Web interface:** Responsive frontend built with HTML, CSS, and JavaScript.
- **JSON persistence:** Course information is stored in a local JSON file.
- **Input validation:** Checks required fields, data types, course statuses, and date formats.
- **Unique course IDs:** Automatically generates an ID for each new course.
- **Error handling:** Returns appropriate HTTP status codes and descriptive error messages.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend application logic |
| Flask | Web framework and REST API |
| JavaScript | Frontend functionality and API requests |
| HTML5 | Webpage structure |
| CSS3 | Interface styling and responsive layout |
| JSON | Course data storage |

## Getting Started

### Prerequisites

- Python 3.10 or newer
- pip
- Git

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/mattwarcher/CodeCraftHub.git
   cd CodeCraftHub
   ```

2. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

3. Activate the virtual environment:

   **Linux / macOS / WSL:**

   ```bash
   source .venv/bin/activate
   ```

   **Windows PowerShell:**

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   python app.py
   ```

6. Open the application in your browser:

   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## API Endpoints

The API is available under `/api/courses`.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/courses` | Retrieve all courses |
| GET | `/api/courses/{id}` | Retrieve a course by ID |
| POST | `/api/courses` | Create a new course |
| PUT | `/api/courses/{id}` | Update an existing course |
| DELETE | `/api/courses/{id}` | Delete a course |

### Example: Create a Course

Send a `POST` request to `/api/courses` with a JSON body:

```json
{
  "name": "Web Development",
  "description": "Learn the fundamentals of web development.",
  "target_date": "2027-06-30",
  "status": "Not Started"
}
```

Valid course statuses:

- `Not Started`
- `In Progress`
- `Completed`

## Project Structure

```text
CodeCraftHub/
│
├── app.py                 # Flask application and REST API
├── courses.json           # Persistent course data
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
│
└── templates/
    └── index.html         # Frontend interface
```

## Data Storage

CodeCraftHub currently uses a local JSON file (`courses.json`) to store course information.

This provides a straightforward persistence mechanism without requiring an external database. Data is retained between application sessions, provided the JSON file is preserved.

## Current Scope and Limitations

This project is designed as a lightweight learning and portfolio application.

- Data is stored locally in JSON rather than a relational database.
- User authentication and account management are not currently implemented.
- The application is intended for local development and demonstration, not production deployment.

## Future Improvements

Potential areas for further development include:

- Database integration using SQLite or PostgreSQL.
- User authentication and authorization.
- Automated unit and API tests.
- Improved search, filtering, and course sorting.
- Deployment to a cloud hosting platform.

## Author

**Matthew Archer**

GitHub: [@mattwarcher](https://github.com/mattwarcher)
