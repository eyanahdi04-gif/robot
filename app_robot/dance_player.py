import time
import json
import urllib.request

class DancePlayer:
    def __init__(self, robot_controller, server_url="http://127.0.0.1:5000"):
        self.robot = robot_controller
        self.server_url = server_url
        self.rid = None

    def parse_dance_file(self, filepath):
        seq = []
        act = {}
        current_section = None

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue

                    if line.startswith('SEQ'):
                        current_section = 'SEQ'
                    elif line == 'ACT':
                        current_section = 'ACT'
                    elif current_section == 'SEQ':
                        seq.append(line)
                    elif current_section == 'ACT':
                        parts = line.split()
                        if parts:
                            color = parts[0]
                            actions = parts[1:]
                            act[color] = actions
            return seq, act
        except FileNotFoundError:
            print(f"Erreur : Le fichier {filepath} est introuvable.")
            return [], {}

    def _send_post(self, endpoint, data=None):
        url = f"{self.server_url}{endpoint}"
        req = urllib.request.Request(url, method="POST")
        req.add_header("Content-Type", "application/json")
        payload = json.dumps(data if data else {}).encode("utf-8")
        try:
            with urllib.request.urlopen(req, data=payload) as response:
                return json.loads(response.read().decode("utf-8"))
        except Exception as e:
            print(f"Erreur de communication avec le serveur sur {endpoint}: {e}")
            return None

    def play_dance(self, filepath):
        seq, act = self.parse_dance_file(filepath)
        if not seq:
            return

        hello_res = self._send_post("/hello")
        if not hello_res or "rid" not in hello_res:
            print("Impossible de s'enregistrer auprès du serveur.")
            return
        self.rid = hello_res["rid"]
        print(f"Robot enregistré avec l'ID : {self.rid}")

        start_res = self._send_post("/start", {"rid": self.rid})
        if not start_res or "max_moves" not in start_res:
            print("Impossible de démarrer la partie.")
            return
        max_moves = start_res["max_moves"]
        print(f"Le serveur demande d'effectuer {max_moves} mouvements.")

        num_file_moves = len(seq)
        for i in range(max_moves):
            print(f"\nMouvement {i+1}/{max_moves} :")
            
            move_code = seq[i % num_file_moves]
            steps = int(move_code[:-1])
            direction = move_code[-1]

            if direction == 'U': self.robot.walk(steps)
            elif direction == 'D': self.robot.walk(-steps)
            elif direction == 'L': self.robot.turn("left")
            elif direction == 'R': self.robot.turn("right")

            col = getattr(self.robot, "get_color", lambda: "N")()

            arm_str = ""
            exp_str = "XNT"
            if col in act:
                color_rules = act[col]
                arms = [a for a in color_rules if a.startswith('A')]
                exps = [e for e in color_rules if e.startswith('X')]
                arm_str = "+".join(arms)
                if exps:
                    exp_str = exps[0]

            if "ALU" in arm_str: self.robot.move_arm("left", "up")
            if "ARU" in arm_str: self.robot.move_arm("right", "up")
            if "ALB" in arm_str: self.robot.move_arm("left", "back")
            if "ARB" in arm_str: self.robot.move_arm("right", "back")
            self.robot.set_expression(exp_str)

            step_data = {"rid": self.rid, "col": col, "arm": arm_str, "exp": exp_str}
            step_res = self._send_post("/step", step_data)
            if step_res:
                print(f"Points obtenus pour ce pas : {step_res.get('points', 0)}")

            time.sleep(1.0)

            self.robot.move_arm("left", "normal")
            self.robot.move_arm("right", "normal")
            self.robot.set_expression("XNT")

        self._send_post("/bye", {"rid": self.rid})
        print("\nBattle terminée et robot déconnecté.")

if __name__ == '__main__':
    class MockRobotController:
        def walk(self, steps): pass
        def turn(self, direction): pass
        def move_arm(self, arm, position): pass
        def set_expression(self, exp): pass
        def get_color(self): return "N"

    robot = MockRobotController()
    player = DancePlayer(robot)
    player.play_dance('exemples/exemple.dance')