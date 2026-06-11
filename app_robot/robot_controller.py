from math import exp
from turtle import position

from martypy import Marty
from PyQt6.QtCore import Qt





class MartyConnection:
     def __init__(self, ip: str = ""):
        self.ip = ip
        self.marty = None

     def connect(self):
        self.marty = Marty("wifi", self.ip)
        self.marty.enable_motors()
        self.marty.get_ready(blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)
        return self.marty



class ControlMarty:
    def __init__(self, marty: Marty):  
        self.marty: Marty = marty      



    def move_forward(self):
        self.marty.walk(num_steps=2, start_foot='auto', turn=0,
                        step_length=30, move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)

    def move_backward(self):
        self.marty.walk(num_steps=2, start_foot='auto', turn=0,
                        step_length=-30, move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)

    def move_left(self):
        self.marty.sidestep(side='left', step_length=100, move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)

    def move_right(self):
        self.marty.sidestep(side='right', step_length=100, move_time=2000, blocking=True)
        self.marty.stand_straight(move_time=2000, blocking=True)

    def circle_dance(self):
        self.marty.circle_dance(side="right", move_time= 2000)
        self.marty.stand_straight(move_time=2000, blocking=True)

    
    
    def show_battery(self):
        return self.marty.get_battery_remaining()

    def check_calibration(self):
        return self.marty.is_calibrated()   




    def move_arm(self, arm, position):
        if arm == "left":
            angle = 90 if position == "up" else (-45 if position == "back" else 0)
            self.marty.move_joint("left_arm", angle, move_time=500)
        elif arm == "right":
            angle = -90 if position == "up" else (45 if position == "back" else 0)
            self.marty.move_joint("right_arm", angle, move_time=500)














