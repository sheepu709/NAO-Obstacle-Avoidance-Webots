#include <stdio.h>
#include "/Applications/Webots.app/Contents/include/controller/c/webots/robot.h"
#include "/Applications/Webots.app/Contents/include/controller/c/webots/distance_sensor.h"
#include "/Applications/Webots.app/Contents/include/controller/c/webots/utils/motion.h"

int main() {
  wb_robot_init();

  int time_step = (int)wb_robot_get_basic_time_step();

  WbDeviceTag leftSonar = wb_robot_get_device("Sonar/Left");
  WbDeviceTag rightSonar = wb_robot_get_device("Sonar/Right");

  wb_distance_sensor_enable(leftSonar, time_step);
  wb_distance_sensor_enable(rightSonar, time_step);

  WbMotionRef forwards =
      wbu_motion_new("../../motions/Forwards50.motion");

  WbMotionRef turnLeft =
      wbu_motion_new("../../motions/TurnLeft60.motion");

  WbMotionRef turnRight =
      wbu_motion_new("../../motions/TurnRight60.motion");

  printf("ABDULLAH TEST 123\n");

  while (wb_robot_step(time_step) != -1) {

  patrol_counter++;

  double left = wb_distance_sensor_get_value(leftSonar);
  double right = wb_distance_sensor_get_value(rightSonar);

  // Obstacle directly ahead
  if (left < 500 && right < 500) {

    printf("Obstacle ahead -> Turn Left\n");

    wbu_motion_play(turnLeft);

    while (!wbu_motion_is_over(turnLeft))
      wb_robot_step(time_step);

    patrol_counter = 0;
  }

  // Patrol rotation every 10 seconds
  else if (patrol_counter >= ROTATE_INTERVAL) {

    printf("Patrol turn\n");

    wbu_motion_play(turnLeft);

    while (!wbu_motion_is_over(turnLeft))
      wb_robot_step(time_step);

    patrol_counter = 0;
  }

  // Default movement
  else {

    if (!wbu_motion_is_playing(forwards))
      wbu_motion_play(forwards);
  }
}

  wb_robot_cleanup();
  return 0;
}
