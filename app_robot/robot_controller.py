from martypy import Marty

class MartyConnection:
    global marty
    marty = Marty("wifi", "192.168.0.105")
    marty.enable_motors
    marty.get_ready(blocking=True)
    marty.stand_straight(move_time=2000, blocking=True)

    def connect(self):
        return Marty("wifi", "192.168.0.105")
