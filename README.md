
## Demo

[![Demo Video](https://img.youtube.com/vi/uxKXCib7TiQ/0.jpg)](https://youtu.be/uxKXCib7TiQ)

# Hand Landmark ROS2 Publisher

Hand keypoint detection using MediaPipe + ROS2 Humble.


## ROS2 Topics Running

![ROS2 Topics](ros2_running.png)

## System Architecture
Video -> MediaPipe HandLandmarker -> ROS2 Node -> Topic Publish

(Deep Learning Model)

/hand_landmarks (PoseArray: 21 points)

/hand_image     (sensor_msgs/Image)

## Application

Hand keypoint detection applied to humanoid robot grasp pose estimation.
The 21 landmark points provide finger joint positions useful for gripper control.

## Environment

- Ubuntu 22.04 (WSL2)
- ROS2 Humble
- MediaPipe 0.10.9
- OpenCV 4.8.1

## Setup

```bash
pip install mediapipe==0.10.9 opencv-python==4.8.1.78
cd ~/ros2_ws
colcon build --packages-select hand_landmark_publisher
```

## Run

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
PYTHONPATH=$PYTHONPATH:/home/ravi/hand_venv/lib/python3.10/site-packages ros2 run hand_landmark_publisher hand_landmark_node
```

## ROS2 Topics

| Topic | Type | Description |
|-------|------|-------------|
| /hand_landmarks | geometry_msgs/PoseArray | 21 hand keypoints (x, y, z) |
| /hand_image | sensor_msgs/Image | Annotated image with landmarks |
