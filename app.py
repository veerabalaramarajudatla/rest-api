from flask import Flask, request, jsonify

app = Flask(__name__)

# Sample Hello
@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({"message":"Hi"})

# simple in-memory list
items = []

# GET all items
@app.route('/items', methods=['GET'])
def get_items():
    return jsonify(items)

# POST new item
@app.route('/items', methods=['POST'])
def add_item():
    data = request.get_json()
    items.append(data)
    return jsonify({"message": "Item added"}), 201

if __name__ == '__main__':
    app.run(debug=True)