#!/usr/bin/env python3

import rospy
import cv2
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge

class QRReader:
    def __init__(self):
        rospy.init_node("qr_reader")

        self.bridge = CvBridge()
        self.detector = cv2.QRCodeDetector()

        image_topic = rospy.get_param("~image_topic", "/camera/image_raw")

        rospy.Subscriber(image_topic, Image, self.image_cb)
        self.pub = rospy.Publisher("/qr_text", String, queue_size=10)

        rospy.loginfo("[QR_READER] Listening to %s", image_topic)

    def image_cb(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except:
            return

        data, bbox, _ = self.detector.detectAndDecode(frame)

        if data:
            rospy.loginfo("[QR_READER] Detected: %s", data)
            self.pub.publish(data)

if __name__ == "__main__":
    QRReader()
    rospy.spin()
