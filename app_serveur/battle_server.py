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
        
        pass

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
