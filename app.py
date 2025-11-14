from flask import Flask, jsonify, request
from datetime import datetime
import argparse

app = Flask(__name__)

# In-memory data store for demo purposes
tasks = [
    {"id": 1, "title": "Learn Flask", "completed": False},
    {"id": 2, "title": "Build an API", "completed": False}
]

@app.route('/')
def home():
    """Root endpoint returning API information"""
    return jsonify({
        "message": "Welcome to Flask API",
        "version": "1.0.0",
        "endpoints": {
            "GET /": "API information",
            "GET /health": "Health check",
            "GET /api/tasks": "Get all tasks",
            "GET /api/tasks/<id>": "Get a specific task",
            "POST /api/tasks": "Create a new task",
            "PUT /api/tasks/<id>": "Update a task",
            "DELETE /api/tasks/<id>": "Delete a task"
        }
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    })

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks"""
    return jsonify({
        "success": True,
        "data": tasks,
        "count": len(tasks)
    })

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({
            "success": False,
            "error": "Task not found"
        }), 404
    return jsonify({
        "success": True,
        "data": task
    })

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    if not request.json or 'title' not in request.json:
        return jsonify({
            "success": False,
            "error": "Title is required"
        }), 400

    new_task = {
        "id": tasks[-1]['id'] + 1 if tasks else 1,
        "title": request.json['title'],
        "completed": request.json.get('completed', False)
    }
    tasks.append(new_task)

    return jsonify({
        "success": True,
        "data": new_task,
        "message": "Task created successfully"
    }), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({
            "success": False,
            "error": "Task not found"
        }), 404

    if not request.json:
        return jsonify({
            "success": False,
            "error": "Invalid request data"
        }), 400

    task['title'] = request.json.get('title', task['title'])
    task['completed'] = request.json.get('completed', task['completed'])

    return jsonify({
        "success": True,
        "data": task,
        "message": "Task updated successfully"
    })

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({
            "success": False,
            "error": "Task not found"
        }), 404

    tasks.remove(task)
    return jsonify({
        "success": True,
        "message": "Task deleted successfully"
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "success": False,
        "error": "Endpoint not found"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "success": False,
        "error": "Internal server error"
    }), 500

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run Flask API server')
    parser.add_argument('--port', type=int, default=5000, help='Port to run the server on (default: 5000)')
    parser.add_argument('--host', type=str, default='0.0.0.0', help='Host to run the server on (default: 0.0.0.0)')
    args = parser.parse_args()

    print(f"Starting Flask API on {args.host}:{args.port}")
    app.run(debug=True, host=args.host, port=args.port)
