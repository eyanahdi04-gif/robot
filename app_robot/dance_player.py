import time

class DancePlayer:
    def __init__(self, robot_controller):
        self.robot = robot_controller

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

                    if line == 'SEQ':
                        current_section = 'SEQ'
                    elif line == 'ACT':
                        current_section = 'ACT'
                    elif current_section == 'SEQ':
                        seq.append(line)
                    elif current_section == 'ACT':
                        parts = line.split()
                        color = parts[0]
                        actions = parts[1:]
                        act[color] = actions
                        
            return seq, act
            
        except FileNotFoundError:
            print(f"Erreur : Le fichier {filepath} est introuvable.")
            return [], {}

    def execute_action(self, action):
        print(f"  -> Exécution : {action}")
        
        if action == "avancer":
            self.robot.walk(1)
        elif action == "reculer":
            self.robot.walk(-1)
        elif action == "tourner_gauche":
            self.robot.turn("left")
        elif action == "tourner_droite":
            self.robot.turn("right")
        elif action == "sauter":
            self.robot.jump()
        elif action == "faire_coucou":
            self.robot.wave()
        elif action == "bip_joyeux":
            self.robot.play_sound("happy")
        elif action == "pause":
            time.sleep(1)
        else:
            print(f"  [!] Action inconnue ignorée : {action}")

    def play_dance(self, filepath):
        seq, act = self.parse_dance_file(filepath)
        
        if not seq:
            print("Aucune séquence de danse à exécuter.")
            return

        print(f"Début de la chorégraphie ({len(seq)} mouvements prévus)...")
        
        for i, move in enumerate(seq):
            print(f"\nÉtape {i+1}/{len(seq)} :")
            
            self.execute_action(move)
            
            detected_color = getattr(self.robot, "get_color", lambda: None)()
            
            if detected_color and detected_color in act:
                print(f"  Couleur {detected_color} détectée ! Déclenchement des actions liées :")
                for color_action in act[detected_color]:
                    self.execute_action(color_action)
            
            time.sleep(0.5) 
            
        print("\nChorégraphie terminée avec succès !")

if __name__ == '__main__':
    class MockRobotController:
        def walk(self, steps): pass
        def turn(self, direction): pass
        def jump(self): pass
        def wave(self): pass
        def play_sound(self, sound_type): pass
        def get_color(self): return "P"

    robot = MockRobotController()
    player = DancePlayer(robot)
    player.play_dance('exemple.dance')