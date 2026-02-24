from flask import Flask, request, jsonify

app = Flask(__name__)

team = []

@app.route('/team', methods = ['GET'])
def get_team():
    return jsonify(team)

@app.route('/team',methods = ['POST'])
def post_team():
    team_data = request.get_json()
    team.append(team_data)
    return jsonify({"message":"Team Member added"}), 201

if __name__ == '__main__':
    app.run(debug=True)