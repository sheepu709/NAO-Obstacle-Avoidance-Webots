#include <stdio.h>
#include <webots/robot.h>
#include <webots/distance_sensor.h>
#include <webots/utils/motion.h>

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

    double left = wb_distance_sensor_get_value(leftSonar);
    double right = wb_distance_sensor_get_value(rightSonar);

    if (left > 1.5 && right > 1.5) {
  printf("Obstacle ahead\n");
}
else if (left > 1.5) {
  printf("Obstacle left\n");
}
else if (right > 1.5) {
  printf("Obstacle right\n");
}
else {
  printf("Path clear\n");
}

  wb_robot_cleanup();
  return 0;
}