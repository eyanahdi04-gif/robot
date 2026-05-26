import os
 
 
class BattleFile:
    
 
    def __init__(self):
        
        self.path = ""
 
        self.move_limit = 0
 
        self.rules = {}
 

    def parse(self, path: str) -> bool:
        
 
        if not os.path.exists(path):
            print(f"[BattleFile] Fichier introuvable : {path}")
            return False
 

        self.path = path
 
        self.move_limit = 0
        self.rules = {}
 

        current_color = None
 
        with open(path, "r", encoding="utf-8") as f:
 

            for line in f:
 

                line = line.strip()

                if not line:
                    continue
                if line.startswith("MVS"):

                    self.move_limit = int(line.split()[1])

                elif line.startswith("["):
                    current_color = line.strip("[]")
                    if current_color not in self.rules:
                        self.rules[current_color] = []
 
                elif current_color is not None and "=" in line:
 
                    parts = line.split("=", maxsplit=1)
 
                    condition_str = parts[0].strip()
                    points_str    = parts[1].strip()
 
                    points = int(points_str)
 
                    if "+" in condition_str:
                        operator = "AND"
                        conditions = condition_str.split("+")
 
                    elif "," in condition_str:
                        operator = "OR"
                        conditions = condition_str.split(",")
 
                    else:
                        operator = "SINGLE"
                        conditions = [condition_str]
 
                    conditions = [c.strip() for c in conditions]

                    rule = {
                        "conditions": conditions,  
                        "operator":   operator,    
                        "points":     points       
                    }
                    self.rules[current_color].append(rule)
 

        return True
 
    def get_points(self, color: str, actions: list) -> int:
        if color not in self.rules:
            return 0
        total = 0
        for rule in self.rules[color]:
            if rule["operator"] == "AND":

                if all(c in actions for c in rule["conditions"]):
                    total += rule["points"]
 
            elif rule["operator"] == "OR":
                if any(c in actions for c in rule["conditions"]):
                    total += rule["points"]

            elif rule["operator"] == "SINGLE":
                if rule["conditions"][0] in actions:
                    total += rule["points"]
 
        return total
 

    def get_move_limit(self) -> int:
        return self.move_limit
 

    def get_rules(self) -> dict:

        return self.rules
 

    def __str__(self) -> str:
        lines = [f"BattleFile : {self.path}"]
        lines.append(f"  MVS      : {self.move_limit} mouvements")
        lines.append(f"  Couleurs : {list(self.rules.keys())}")
        for color, rules in self.rules.items():
            lines.append(f"  [{color}] → {len(rules)} règle(s)")
        return "\n".join(lines)
 
 

if __name__ == "__main__":
 

    test_content = """MVS 10
[N]
ALB+ARB=1
ALU=-1
ARU=-1
ALB=1
ARB=1
XSD=1
XNG=-1
[B]
ALB,ARB,ALU,ARU=-1
XSD=2
[R]
ALU+ARU=2
ALU,ARU=1
ALB,ARB=1
XNG=3
XSD=-2
XNT=-1
"""

    with open("test.battle", "w") as f:
        f.write(test_content)

    bf = BattleFile()
    bf.parse("test.battle")

    print(bf)
    print()

    actions_test = ["ALB", "ARB"]
    pts = bf.get_points("N", actions_test)
    print(f"Test [N] avec {actions_test} → {pts} points")

    actions_test2 = ["ALU", "ARU"]
    pts2 = bf.get_points("R", actions_test2)
    print(f"Test [R] avec {actions_test2} → {pts2} points")
 