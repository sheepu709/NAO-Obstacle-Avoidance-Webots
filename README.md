# NAO Obstacle Avoidance Using Sonar Sensors in Webots

## Student Information

**Name:** Abdullah Butt
**Student ID:** 25002775

---

## Project Overview

This project presents the design, implementation, and evaluation of an autonomous obstacle avoidance system for the NAO humanoid robot using sonar sensors within the Webots simulation environment.

The primary objective was to enable the robot to navigate autonomously in an environment containing multiple obstacles while avoiding collisions without human intervention. The project focuses on reactive navigation using real-time sensor feedback rather than map-based navigation or computer vision techniques.

The final system successfully demonstrates autonomous obstacle detection, decision-making, and avoidance behaviour using only the NAO robot's built-in sonar sensors.

---

## Project Objectives

* Develop an autonomous obstacle avoidance controller.
* Utilize only sonar sensors for environmental perception.
* Implement real-time decision-making.
* Enable continuous navigation without collisions.
* Evaluate robot performance in multiple obstacle configurations.
* Demonstrate reliable obstacle avoidance within Webots.

---

## System Architecture

The solution consists of four major components:

### 1. Environment Layer

The environment contains multiple barrel obstacles placed throughout the simulation area. These obstacles create navigation challenges for the robot and provide test scenarios for evaluating obstacle avoidance behaviour.

### 2. Sensing Layer

The NAO robot utilizes:

* Left Sonar Sensor
* Right Sonar Sensor

These sensors continuously measure distances to nearby obstacles and provide environmental awareness.

### 3. Decision Layer

The controller analyses sensor readings and classifies the environment into:

* Obstacle Left
* Obstacle Right
* Obstacle Ahead
* Path Clear

Based on this classification, an appropriate navigation action is selected.

### 4. Actuation Layer

The robot executes predefined Webots motion files:

* Forward Walking
* Left Turn
* Right Turn

These motion files allow smooth and realistic humanoid movement.

---

## Technologies Used

### Simulation Software

* Webots

### Programming Language

* C

### Robot Platform

* NAO Humanoid Robot

### Libraries

* robot.h
* distance_sensor.h
* motion.h

---

## Controller Logic

The controller follows a reactive obstacle avoidance strategy.

### Workflow

1. Initialize robot.
2. Enable sonar sensors.
3. Read sensor values.
4. Determine obstacle position.
5. Execute appropriate movement.
6. Repeat continuously.

### Behaviour Rules

| Condition         | Action       |
| ----------------- | ------------ |
| Obstacle on Left  | Turn Right   |
| Obstacle on Right | Turn Left    |
| Obstacle Ahead    | Turn Left    |
| No Obstacle       | Move Forward |

---

## Code Structure

### Robot Initialization

```c
wb_robot_init();
```

Initializes the robot and establishes communication with the Webots simulation.

### Sensor Configuration

```c
wb_distance_sensor_enable(leftSonar, time_step);
wb_distance_sensor_enable(rightSonar, time_step);
```

Activates both sonar sensors.

### Motion Loading

```c
wbu_motion_new();
```

Loads predefined NAO movement files.

### Sensor Reading

```c
wb_distance_sensor_get_value();
```

Retrieves real-time distance measurements.

### Decision Making

Conditional statements evaluate sensor readings and determine navigation behaviour.

### Motion Execution

Appropriate motion sequences are executed according to obstacle position.

---

## Results

Testing demonstrated successful obstacle avoidance in multiple obstacle configurations.

Key observations:

* Obstacles were consistently detected.
* Collision avoidance was successful.
* Real-time operation was maintained.
* Navigation remained autonomous throughout testing.
* Sonar readings accurately reflected obstacle proximity.

Typical sensor readings:

| Situation       | Reading   |
| --------------- | --------- |
| Clear Path      | ~2.55     |
| Nearby Obstacle | 0.3 – 0.8 |

These measurements were used to calibrate obstacle detection thresholds.

---

## Challenges Encountered

Several technical challenges were encountered during development:

* Webots controller compilation errors
* Dynamic library linking issues
* Motion file execution problems
* Sensor threshold calibration
* Runtime configuration errors

Each issue was systematically diagnosed and resolved through testing and debugging.

---

## Evaluation

The project successfully achieved its objectives.

### Strengths

* Reliable obstacle avoidance
* Low computational complexity
* Real-time performance
* Stable navigation behaviour
* Effective use of sonar sensing

### Limitations

* No environment mapping
* No localisation system
* No path planning
* Possible repeated exploration of visited areas

---

## Future Improvements

Potential future enhancements include:

* SLAM (Simultaneous Localization and Mapping)
* Camera-based object recognition
* Path planning algorithms
* Machine learning navigation strategies
* Multi-sensor fusion

---

## Repository Information

Repository Name:

NAO-Obstacle-Avoidance-Webots

Author:

Abdullah Butt

Year:

2026

---

## Conclusion

This project successfully developed an autonomous obstacle avoidance controller for the NAO humanoid robot using sonar sensors within the Webots simulation environment. The final implementation demonstrated reliable obstacle detection and avoidance behaviour while maintaining continuous autonomous navigation. The project provided practical experience in robotics, sensor integration, control systems, simulation environments, and autonomous decision-making. The completed system serves as a strong foundation for future research involving intelligent robotic navigation and autonomous systems.
