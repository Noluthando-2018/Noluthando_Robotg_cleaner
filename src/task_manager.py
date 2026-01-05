#!/usr/bin/env python3
import rospy, yaml, actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal
from tf.transformations import quaternion_from_euler

class TaskManager:
    def __init__(self):
        rospy.init_node("task_manager")

        self.client = actionlib.SimpleActionClient("move_base", MoveBaseAction)
        self.client.wait_for_server()

        mission_file = rospy.get_param("~mission_file")
        with open(mission_file) as f:
            self.mission = yaml.safe_load(f)

    def go_to(self, goal):
        mb_goal = MoveBaseGoal()
        mb_goal.target_pose.header.frame_id = "map"
        mb_goal.target_pose.header.stamp = rospy.Time.now()
        mb_goal.target_pose.pose.position.x = goal["x"]
        mb_goal.target_pose.pose.position.y = goal["y"]

        q = quaternion_from_euler(0, 0, goal["yaw"])
        mb_goal.target_pose.pose.orientation.x = q[0]
        mb_goal.target_pose.pose.orientation.y = q[1]
        mb_goal.target_pose.pose.orientation.z = q[2]
        mb_goal.target_pose.pose.orientation.w = q[3]

        self.client.send_goal(mb_goal)
        self.client.wait_for_result(rospy.Duration(60))

    def run(self):
        for room in self.mission["rooms"]:
            rospy.loginfo("Going to %s entrance", room)
            self.go_to(self.mission[room]["entry_goal"])
            cleaning_goals = self.mission[room].get("cleaning_goals", [])
            
            if len(cleaning_goals)==0:
            	rospy.logwarn("No cleaning goals for %s, skipping cleaning", room)
            	continue

            rospy.loginfo("Cleaning %s", room)
            for p in cleaning_goals:
                self.go_to(p)

        rospy.loginfo("Mission finished")

if __name__ == "__main__":
    TaskManager().run()
