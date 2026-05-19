from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

robots = {}
activity_log = []

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    name = data['name']
    robots[name] = {
        "actions": [],
        "connected_at": datetime.now().strftime("%H:%M:%S")
    }
    print(f"[+] Robot registered: {name}")
    return jsonify({"status": "ok", "message": f"{name} registered"})

@app.route('/action', methods=['POST'])
def receive_action():
    data = request.json
    name = data['name']
    action = data['action']
    robots[name]["actions"].append(action)
    log = f"[{datetime.now().strftime('%H:%M:%S')}] {name} → {action}"
    activity_log.append(log)
    print(log)
    return jsonify({"status": "received", "robot": name, "action": action})

@app.route('/robots', methods=['GET'])
def list_robots():
    return jsonify({"robots": list(robots.keys())})

@app.route('/actions/<robot_name>', methods=['GET'])
def get_actions(robot_name):
    return jsonify({"robot": robot_name, "actions": robots[robot_name]["actions"]})

@app.route('/reset', methods=['POST'])
def reset():
    robots.clear()
    activity_log.clear()
    return jsonify({"status": "ok", "message": "Battle reset"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)