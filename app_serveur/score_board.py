class ScoreBoard:
 
    def __init__(self):
        self.scores = {}
        self.move_counts = {}
        self.started = {}

    def register_robot(self, robot_id: str):
        if robot_id not in self.scores:
            self.scores[robot_id]      = 0
            self.move_counts[robot_id] = 0
            print(f"[ScoreBoard] Robot enregistré : {robot_id}")
 
    def is_registered(self, robot_id: str) -> bool:
        return robot_id in self.scores
 
    def add_points(self, robot_id: str, points: int):
        if robot_id in self.scores:
            self.scores[robot_id] += points
 
    def increment_moves(self, robot_id: str):
        if robot_id in self.move_counts:
            self.move_counts[robot_id] += 1
 
    def get_score(self, robot_id: str) -> int:
        return self.scores.get(robot_id, 0)
 
    def get_move_count(self, robot_id: str) -> int:
        return self.move_counts.get(robot_id, 0)
 
    def get_all_scores(self) -> dict:
        
        result = {}
        for robot_id in self.scores:
            result[robot_id] = {
                "score": self.scores[robot_id],
                "moves": self.move_counts[robot_id]
            }
        return result
 

    def get_winner(self) -> str:

        if not self.scores:
            return ""
        return max(self.scores, key=self.scores.get)
 

    def get_robot_ids(self) -> list:

        return list(self.scores.keys())
 
    def reset(self):
        for robot_id in self.scores:
            self.scores[robot_id]      = 0
            self.move_counts[robot_id] = 0

    def start_robot(self, robot_id: str):
        if robot_id in self.scores:
            self.started[robot_id] = True

    def is_started(self, robot_id: str) -> bool:
        return self.started.get(robot_id, False)
 
    def __str__(self) -> str:

        lines = ["ScoreBoard :"]
        for robot_id in self.scores:
            lines.append(
                f"  {robot_id} → score={self.scores[robot_id]:+d} "
                f"| mouvements={self.move_counts[robot_id]}"
            )
        if not self.scores:
            lines.append("  (aucun robot enregistré)")
        return "\n".join(lines)