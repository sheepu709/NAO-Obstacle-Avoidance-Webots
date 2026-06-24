from controller import Robot
import numpy as np
import cv2
import os

robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Motors
leftMotor = robot.getDevice('left wheel motor')
rightMotor = robot.getDevice('right wheel motor')

leftMotor.setPosition(float('inf'))
rightMotor.setPosition(float('inf'))
leftMotor.setVelocity(0.0)
rightMotor.setVelocity(0.0)

# Camera
camera = robot.getDevice('camera')
camera.enable(timestep)

# Folder for images
if not os.path.exists("captures"):
    os.makedirs("captures")

image_counter = 0
capture_cooldown = 0

while robot.step(timestep) != -1:

    image = camera.getImage()
    width = camera.getWidth()
    height = camera.getHeight()

    img = np.frombuffer(image, np.uint8).reshape((height, width, 4))
    img_bgr = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

    # === ORANGE DETECTION ===
    lower_orange = np.array([5, 100, 100])
    upper_orange = np.array([20, 255, 255])

    mask = cv2.inRange(hsv, lower_orange, upper_orange)

    # Clean noise
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    state = "SEARCH"
    size = 0

    if contours:
        largest = max(contours, key=cv2.contourArea)
        size = cv2.contourArea(largest)

        if size > 200:
            (x, y), radius = cv2.minEnclosingCircle(largest)
            cx = int(x)

            # Draw detection
            cv2.circle(img_bgr, (int(x), int(y)), int(radius), (0,255,0), 2)

            # Position logic
            if cx < width/3:
                state = "LEFT"
            elif cx > 2*width/3:
                state = "RIGHT"
            else:
                state = "CENTER"

    # Distance logic
    if size > 5000:
        state = "STOP"

    # === MOVEMENT ===
    if state == "LEFT":
        leftMotor.setVelocity(-2.0)
        rightMotor.setVelocity(2.0)

    elif state == "RIGHT":
        leftMotor.setVelocity(2.0)
        rightMotor.setVelocity(-2.0)

    elif state == "CENTER":
        leftMotor.setVelocity(3.5)
        rightMotor.setVelocity(3.5)

        # Capture image
        if capture_cooldown == 0:
            filename = f"captures/ball_{image_counter}.png"
            cv2.imwrite(filename, img_bgr)
            print("Saved:", filename)
            image_counter += 1
            capture_cooldown = 20

    elif state == "STOP":
        leftMotor.setVelocity(0.0)
        rightMotor.setVelocity(0.0)

    elif state == "SEARCH":
        leftMotor.setVelocity(1.5)
        rightMotor.setVelocity(-1.5)

    # Cooldown
    if capture_cooldown > 0:
        capture_cooldown -= 1

    # === VISUAL DEBUG ===
    cv2.line(img_bgr, (int(width/3), 0), (int(width/3), height), (255,255,0), 2)
    cv2.line(img_bgr, (int(2*width/3), 0), (int(2*width/3), height), (255,255,0), 2)

    cv2.putText(img_bgr, f"STATE: {state}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    cv2.putText(img_bgr, f"SIZE: {int(size)}", (10,60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.imshow("Robot Vision", img_bgr)
    cv2.waitKey(1)