from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

@app.route('/api/status', methods=['GET'])
def api_status():
    return jsonify({'status': 'ok', 'message': 'API is running'})

@app.route('/api/echo', methods=['POST'])
def api_echo():
    payload = request.get_json(silent=True)
    if not payload:
        return jsonify({'error': 'No JSON body provided'}), 400
    return jsonify({'echo': payload})

@app.route('/api/greet/<name>', methods=['GET'])
def api_greet(name):
    return jsonify({'message': f'Hello, {name}!'})

# In-memory storage for CRUD demo
items = [
    {'id': 1, 'name': 'Item 1', 'description': 'First item'},
    {'id': 2, 'name': 'Item 2', 'description': 'Second item'}
]
next_id = 3

@app.route('/api/items', methods=['GET'])
def get_all_items():
    return jsonify({'items': items})

@app.route('/api/items/<int:item_id>', methods=['GET'])
def get_item_by_id(item_id):
    item = next((x for x in items if x['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    return jsonify(item)

@app.route('/api/items', methods=['POST'])
def create_item():
    global next_id
    data = request.get_json(silent=True)
    if not data or 'name' not in data:
        return jsonify({'error': 'Missing name field'}), 400
    item = {
        'id': next_id,
        'name': data['name'],
        'description': data.get('description', '')
    }
    items.append(item)
    next_id += 1
    return jsonify(item), 201

@app.route('/api/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.get_json(silent=True)
    if not data or 'name' not in data:
        return jsonify({'error': 'Missing name field'}), 400
    item = next((x for x in items if x['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    item['name'] = data['name']
    item['description'] = data.get('description', '')
    return jsonify(item)

@app.route('/api/items/<int:item_id>', methods=['PATCH'])
def patch_item(item_id):
    data = request.get_json(silent=True)
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    item = next((x for x in items if x['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    if 'name' in data:
        item['name'] = data['name']
    if 'description' in data:
        item['description'] = data['description']
    return jsonify(item)

@app.route('/api/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global items
    item = next((x for x in items if x['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    items = [x for x in items if x['id'] != item_id]
    return jsonify({'message': 'Item deleted'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
