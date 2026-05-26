def parse_dance_file(filepath):
    seq = []
    act = {}
    current_section = None

    with open(filepath) as f:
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


def get_actions_for_color(act, color):
    return act.get(color, [])


if __name__ == '__main__':
    seq, act = parse_dance_file('exemples/exemple.dance')

    print("=== SEQ (movement sequence) ===")
    for i, move in enumerate(seq):
        print(f"  Step {i+1}: {move}")

    print()
    print("=== ACT (actions per color) ===")
    for color, actions in act.items():
        print(f"  Color {color} → {actions}")

    print()
    print("Actions on RED tile        :", get_actions_for_color(act, 'R'))
    print("Actions on BLUE tile       :", get_actions_for_color(act, 'B'))
    print("Actions on GREEN tile      :", get_actions_for_color(act, 'G'))
    print("Actions on YELLOW tile     :", get_actions_for_color(act, 'Y'))
    print("Actions on PINK tile       :", get_actions_for_color(act, 'P'))
    print("Actions on LIGHT BLUE tile :", get_actions_for_color(act, 'LC'))