#!/usr/bin/env python3

import rospy
import yaml
import actionlib
import rospkg
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from std_msgs.msg import String
from math import sin, cos

class TaskManager:
    def __init__(self):
        rospy.init_node('task_manager_node')
        
        # YAML dosyasini dinamik olarak bul ve oku
        rospack = rospkg.RosPack()
        config_path = rospack.get_path('robotik_final') + '/config/mission.yaml'
        
        with open(config_path, 'r') as file:
            self.mission_data = yaml.safe_load(file)
            
        self.locations = self.mission_data['locations']
        self.results = {}
        self.current_qr = None
        
        # QR sonuclarini dinle
        rospy.Subscriber('/qr_result', String, self.qr_callback)
        
        # Navigasyon sistemine baglan (INIT)
        self.client = actionlib.SimpleActionClient('move_base', MoveBaseAction)
        rospy.loginfo("Navigasyon sistemi bekleniyor (INIT)...")
        self.client.wait_for_server()
        rospy.loginfo("Navigasyon sistemi hazir.")
        
    def qr_callback(self, msg):
        self.current_qr = msg.data
        
    def run(self):
        for loc in self.locations:
            rospy.loginfo(f"Hedef: {loc} (GO_TO_LOCATION)")
            goal_data = self.mission_data[loc]['goal']
            expected_qr = self.mission_data[loc]['qr_expected']
            
            # Hedef koordinatlarini ayarla
            goal = MoveBaseGoal()
            goal.target_pose.header.frame_id = "map"
            goal.target_pose.header.stamp = rospy.Time.now()
            goal.target_pose.pose.position.x = goal_data['x']
            goal.target_pose.pose.position.y = goal_data['y']
            
            # Yaw acisini quaternion'a cevir
            yaw = goal_data['yaw']
            goal.target_pose.pose.orientation.z = sin(yaw/2.0)
            goal.target_pose.pose.orientation.w = cos(yaw/2.0)
            
            # Hedefe git ve maksimum 90 saniye bekle
            self.client.send_goal(goal)
            self.client.wait_for_result(rospy.Duration(90))
            
            if self.client.get_state() == actionlib.GoalStatus.SUCCEEDED:
                rospy.loginfo(f"{loc} noktasina ulasildi. QR bekleniyor (QR_VERIFY)...")
                
                # QR dogrulama (en az 2 deneme)
                verified = False
                for attempt in range(2):
                    rospy.sleep(3) # Kameranin okumasi icin 3 saniye sure ver
                    if self.current_qr == expected_qr:
                        rospy.loginfo("Gorev noktasi dogrulandi")
                        self.results[loc] = "SUCCESS"
                        verified = True
                        break
                    else:
                        rospy.logwarn(f"QR okunamadi veya yanlis. Deneme: {attempt+1}")
                        
                if not verified:
                    self.results[loc] = "SKIPPED"
            else:
                rospy.logerr(f"{loc} noktasina ulasilamadi.")
                self.results[loc] = "FAIL"
                
            self.current_qr = None
            rospy.loginfo("NEXT_LOCATION")
            
        # Tum gorevler bitince raporu yazdir (FINISH)
        rospy.loginfo("--- GOREV RAPORU ---")
        for loc, status in self.results.items():
            rospy.loginfo(f"{loc}: {status}")

if __name__ == '__main__':
    try:
        tm = TaskManager()
        tm.run()
    except rospy.ROSInterruptException:
        pass
