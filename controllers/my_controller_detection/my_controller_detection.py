from controller import Robot

robot = Robot()

left = robot.getDevice('left wheel motor')
right = robot.getDevice('right wheel motor')

left.setPosition(float('inf'))
right.setPosition(float('inf'))

left.setVelocity(11.0)
right.setVelocity(11.0)

while robot.step(64) != -1:
    pass