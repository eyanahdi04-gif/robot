from flask import Flask, request, jsonify
import threading
 
import uuid
 
from battle_file import BattleFile
from score_board import ScoreBoard
 
 
class BattleServer:
    VERSION = "1.2"
 
    def __init__(self):
        self.app          = Flask(__name__)
        self.battle_file  = BattleFile()
        self.scoreboard   = ScoreBoard()
        self.host         = "0.0.0.0"
        self.port         = 5000
        self.running      = False
        self.thread       = None
 
        self._register_routes()

        self.log_callback = print
 
    def load_battle_file(self, path: str) -> bool:
        return self.battle_file.parse(path)
 
    def _register_routes(self):
 
        self.app.add_url_rule(
            "/", "root",
            self._root,
            methods=["GET"]
        )
 
        self.app.add_url_rule(
            "/hello", "hello",
            self._hello,
            methods=["POST"]
        )

        self.app.add_url_rule(
            "/start", "start",
            self._start,
            methods=["POST"]
        )

        self.app.add_url_rule(
            "/step", "step",
            self._step,
            methods=["POST"]
        )

        self.app.add_url_rule(
            "/score", "score",
            self._score,
            methods=["GET"]
        )

        self.app.add_url_rule(
            "/bye", "bye",
            self._bye,
            methods=["POST"]
        )
 
        
        
    
    def _root(self):
        return self.VERSION, 200

    def _hello(self):

        rid = uuid.uuid4().hex[:6].upper()
        self.scoreboard.register_robot(rid)
 
        self.log_callback(f"[HELLO] Robot enregistré : {rid}")
     
        return rid, 200

    def _start(self):
 
        data = request.get_json()

        if not data or "rid" not in data:
            return jsonify({"error": "rid manquant"}), 400
 
        rid = data["rid"]
 
        if not self.scoreboard.is_registered(rid):
            return jsonify({"error": f"Robot {rid} inconnu"}), 403
 
        self.scoreboard.start_robot(rid)
        mvs = self.battle_file.get_move_limit()
 
        self.log_callback(f"[START] Robot {rid} démarre — {mvs} mouvements")
        return str(mvs), 200
 
    def _step(self):
 
        data = request.get_json()
 
        if not data:
            return jsonify({"error": "Aucune donnée reçue"}), 400
        rid = data.get("rid", "")
        col = data.get("col", "N")   
        arm = data.get("arm", "")    
        exp = data.get("exp", "")    

        if not rid:
            return jsonify({"error": "rid manquant"}), 400

        if not self.scoreboard.is_registered(rid):
            return jsonify({"error": f"Robot {rid} inconnu"}), 403

        if not self.scoreboard.is_started(rid):
            return jsonify({"error": "Robot non démarré, appeler /start d'abord"}), 403
 
        move_limit    = self.battle_file.get_move_limit()
        current_moves = self.scoreboard.get_move_count(rid)
 
        if current_moves >= move_limit:
            return jsonify({
                "error": f"Limite de {move_limit} mouvements atteinte"
            }), 403
 

        if arm:
            arm_list = [a.strip() for a in arm.replace("+", ",").split(",")]
        else:
            arm_list = []
 
        actions = arm_list + ([exp] if exp else [])
 
        points = self.battle_file.get_points(col, actions)
 
        self.scoreboard.add_points(rid, points)
        self.scoreboard.increment_moves(rid)
 
        total = self.scoreboard.get_score(rid)
 
        self.log_callback(f"[STEP] {rid} | col={col} | arm={arm} | exp={exp} | points={points:+d} | total={total}")
 
        return str(points), 200
 
    def _score(self):

        rid = request.args.get("rid", "")
 
        if not rid:
            return jsonify({"error": "rid manquant"}), 400
 
        if not self.scoreboard.is_registered(rid):
            return jsonify({"error": f"Robot {rid} inconnu"}), 403
 
        score = self.scoreboard.get_score(rid)
        return str(score), 200
 
    def _bye(self):
        data = request.get_json()
 
        if not data or "rid" not in data:
            return jsonify({"error": "rid manquant"}), 400
 
        rid = data["rid"]
 
        if not self.scoreboard.is_registered(rid):
            return jsonify({"error": f"Robot {rid} inconnu"}), 403

        self.scoreboard.unregister_robot(rid)
 
        print(f"[BYE] Robot déconnecté : {rid}")
        return "", 204
 
    def start(self):
        if self.running:
            self.log_callback(f"[BYE] Robot déconnecté : {rid}")
            return
 
        self.running = True
        self.thread  = threading.Thread(target=self._run_server, daemon=True)
        self.thread.start()
        print(f"[BattleServer] Serveur démarré sur {self.host}:{self.port}")
 
    def _run_server(self):
        self.app.run(
            host=self.host,
            port=self.port,
            use_reloader=False,
            debug=False
        )

    def stop(self):
        self.running = False
        print("[BattleServer] Serveur arrêté")
 
if __name__ == "__main__":
    import time
 
    server = BattleServer()
    server.load_battle_file("test.battle")
    server.start()
 
    print("\nServeur disponible sur http://localhost:5000")
    print("Routes disponibles :")
    print("  GET  /          → version du serveur")
    print("  POST /hello     → enregistre un robot, retourne son ID")
    print("  POST /start     → démarre chorégraphie, retourne MVS")
    print("  POST /step      → envoie un pas, retourne les points")
    print("  GET  /score     → score d'un robot (?rid=XXX)")
    print("  POST /bye       → déconnecte un robot")
    print("\nCtrl+C pour arrêter\n")
 
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        server.stop()
