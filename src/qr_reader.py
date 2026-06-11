#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import Image
from std_msgs.msg import String
from cv_bridge import CvBridge, CvBridgeError
import cv2

class QRReader:
    def __init__(self):
        rospy.init_node('qr_reader_node')
        self.bridge = CvBridge()
        
        # OpenCV'nin dahili QR okuyucusunu baslat
        self.qr_detector = cv2.QRCodeDetector()
        
        # Kameraya abone ol ve okuyucuyu yayinla
        self.image_sub = rospy.Subscriber('/camera/rgb/image_raw', Image, self.image_callback)
        self.qr_pub = rospy.Publisher('/qr_result', String, queue_size=10)
        
        self.last_qr_data = ""
        rospy.loginfo("OpenCV QR Okuyucu baslatildi. Kamera goruntusu bekleniyor...")

    def image_callback(self, data):
        try:
            # Goruntuyu OpenCV formatina cevir
            cv_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
        except CvBridgeError as e:
            rospy.logerr(e)
            return

        # QR kodu tespit et ve coz
        qr_data, bbox, _ = self.qr_detector.detectAndDecode(cv_image)
        
        # Eger bir veri okunduysa
        if qr_data:
            if qr_data != self.last_qr_data:
                rospy.loginfo(f"QR Kod Okundu: {qr_data}")
                self.last_qr_data = qr_data
            
            # Veriyi task_manager'a gonder
            self.qr_pub.publish(qr_data)

if __name__ == '__main__':
    try:
        reader = QRReader()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
