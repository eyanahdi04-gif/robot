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
            "/bye", "bye",
            self._bye,
            methods=["POST"]
        )
        
        pass
    
    def _root(self):
        return self.VERSION, 200

    def _hello(self):

        rid = uuid.uuid4().hex[:6].upper()
        self.scoreboard.register_robot(rid)
 
        print(f"[HELLO] Nouveau robot enregistré : {rid}")
        return rid, 200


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
            print("[BattleServer] Serveur déjà en cours d'exécution")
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
    print("\nServeur sur http://localhost:5000")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        server.stop()
