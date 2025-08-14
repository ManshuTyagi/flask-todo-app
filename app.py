from flask import Flask, jsonify, request, abort

app = Flask(__name__)

todos = [
    {"id": 1, "title": "Learn Flask", "done": False},
    {"id": 2, "title": "Build a Docker image", "done": False},
]

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify(todos)

@app.route('/todos', methods=['POST'])
def create_todo():
    if not request.json or 'title' not in request.json:
        abort(400)
    todo = {
        'id': todos[-1]['id'] + 1 if todos else 1,
        'title': request.json['title'],
        'done': False
    }
    todos.append(todo)
    return jsonify(todo), 201

@app.route('/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = next((t for t in todos if t['id'] == todo_id), None)
    if not todo or not request.json:
        abort(404)
    todo['title'] = request.json.get('title', todo['title'])
    todo['done'] = request.json.get('done', todo['done'])
    return jsonify(todo)

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t['id'] != todo_id]
    return jsonify({'result': True})

if __name__ == '__main__':
    # Listen on all interfaces (for Docker compatibility)
    app.run(host='0.0.0.0', port=5000)
