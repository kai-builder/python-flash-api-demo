# Flask API Project

A simple Flask REST API for managing tasks with CRUD operations.

## Features

- RESTful API endpoints
- Task management (Create, Read, Update, Delete)
- Health check endpoint
- Error handling
- JSON responses

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Create a virtual environment:
```bash
python3 -m venv venv
```

2. Activate the virtual environment:
```bash
# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Root
- **GET** `/` - Get API information and available endpoints

### Health Check
- **GET** `/health` - Check API health status

### Tasks
- **GET** `/api/tasks` - Get all tasks
- **GET** `/api/tasks/<id>` - Get a specific task by ID
- **POST** `/api/tasks` - Create a new task
- **PUT** `/api/tasks/<id>` - Update a task
- **DELETE** `/api/tasks/<id>` - Delete a task

## Usage Examples

### Get all tasks
```bash
curl http://localhost:5000/api/tasks
```

### Get a specific task
```bash
curl http://localhost:5000/api/tasks/1
```

### Create a new task
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "New Task", "completed": false}'
```

### Update a task
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Task", "completed": true}'
```

### Delete a task
```bash
curl -X DELETE http://localhost:5000/api/tasks/1
```

## Response Format

All responses are in JSON format with the following structure:

Success response:
```json
{
  "success": true,
  "data": { ... },
  "message": "Optional message"
}
```

Error response:
```json
{
  "success": false,
  "error": "Error message"
}
```

## Project Structure

```
flash-api/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Development

This is a simple demo API using in-memory storage. For production use, consider:
- Adding a database (PostgreSQL, MongoDB, etc.)
- Implementing authentication and authorization
- Adding input validation
- Using environment variables for configuration
- Adding logging
- Writing tests

## License

MIT
