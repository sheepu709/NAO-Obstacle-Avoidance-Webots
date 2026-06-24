from controller import Robot

robot = Robot()

print("STARTED")

while robot.step(64) != -1:
    print("RUNNING")