import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseArray, Pose
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import mediapipe as mp
import sys

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

class HandLandmarkPublisher(Node):
    def __init__(self, video_path):
        super().__init__("hand_landmark_publisher")
        self.pub_landmarks = self.create_publisher(PoseArray, "/hand_landmarks", 10)
        self.pub_image = self.create_publisher(Image, "/hand_image", 10)
        self.bridge = CvBridge()
        self.cap = cv2.VideoCapture(video_path)
        self.timer = self.create_timer(0.033, self.process_frame)
        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path="/home/ravi/hand_landmarker.task"),
            running_mode=VisionRunningMode.IMAGE,
            num_hands=2)
        self.landmarker = HandLandmarker.create_from_options(options)
        self.get_logger().info("Hand Landmark Publisher started!")

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().info("動画終了")
            rclpy.shutdown()
            return
        h, w, _ = frame.shape
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB,
                           data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        result = self.landmarker.detect(mp_image)
        pose_array = PoseArray()
        pose_array.header.stamp = self.get_clock().now().to_msg()
        pose_array.header.frame_id = "camera"
        if result.hand_landmarks:
            for hand in result.hand_landmarks:
                for lm in hand:
                    pose = Pose()
                    pose.position.x = lm.x
                    pose.position.y = lm.y
                    pose.position.z = lm.z
                    pose_array.poses.append(pose)
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    cv2.circle(frame, (cx, cy), 8, (0, 255, 0), -1)
        self.pub_landmarks.publish(pose_array)
        img_msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
        self.pub_image.publish(img_msg)
        if len(pose_array.poses) > 0:
            self.get_logger().info(f"検出: {len(pose_array.poses)}点publish済み")

def main():
    rclpy.init()
    video_path = sys.argv[1] if len(sys.argv) > 1 else "/mnt/c/Users/ravi/Pictures/Camera Roll/WIN_20260629_16_44_24_Pro.mp4"
    node = HandLandmarkPublisher(video_path)
    rclpy.spin(node)

if __name__ == "__main__":
    main()
