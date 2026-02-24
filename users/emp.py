from flask import Flask, request, jsonify

app = Flask(__name__)

# Test API
@app.route('/test', methods = ['GET'])
def get_test():
    return jsonify({"Test":"Success"})

# Dist
emp_list = []

# Post Request
@app.route('/addemp', methods = ['POST'])
def post_emp():
    emp_data = request.get_json()
    emp_list.append(emp_data)
    return jsonify({"message":"Team Member added"}), 201

# Get Request
@app.route('/getemp', methods = ['GET'])
def get_emp():
    return jsonify(emp_list)

if __name__ == '__main__':
    app.run(debug=True)