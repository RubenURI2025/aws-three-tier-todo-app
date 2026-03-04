from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This allows requests from your browser / ALB domain

# RDS connection settings
app.config['MYSQL_HOST'] = '********************************************'
app.config['MYSQL_USER'] = '******************'     # This is username here
app.config['MYSQL_PASSWORD'] = '****************'   # ← Insert Password here
app.config['MYSQL_DB'] = 'todo_app'

mysql = MySQL(app)

# GET all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM todos")
    rows = cur.fetchall()
    cur.close()

    todos = [
        {
            'id': row[0],
            'title': row[1],
            'description': row[2],
            'completed': bool(row[3])
        }
        for row in rows
    ]

    return jsonify(todos)

# POST - add new todo
@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400

    title = data['title']
    description = data.get('description', '')

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO todos (title, description) VALUES (%s, %s)",
        (title, description)
    )
    mysql.connection.commit()
    cur.close()

    return jsonify({'message': 'Todo added successfully'}), 201

# DELETE - remove todo by id
@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM todos WHERE id = %s", (todo_id,))
    mysql.connection.commit()
    deleted = cur.rowcount > 0
    cur.close()

    if deleted:
        return jsonify({'message': 'Todo deleted successfully'}), 200
    else:
        return jsonify({'error': 'Todo not found'}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
