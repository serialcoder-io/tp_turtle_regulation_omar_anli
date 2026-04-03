import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
import math
from std_msgs.msg import Bool

class SetWaypoint(Node):
    def __init__(self):
        super().__init__('set_way_point')

        # Subscriber au topic /turtle1/pose
        self.subscription = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        # Publisher pour cmd_vel
        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.publisher_is_moving = self.create_publisher(
            Bool,
            '/is_moving',
            10
        )

        # Initialisation des variables
        self.pose = None
        self.waypoint_x = 7.0
        self.waypoint_y = 7.0
        self.Kp = 2.0
        self.Kp_linear = 5.0
    

    def compute_euclidean_distance(self):
        dx = self.waypoint_x - self.pose.x
        dy = self.waypoint_y - self.pose.y
        return math.sqrt(dx**2 + dy**2)

    def pose_callback(self, msg):
        self.pose = msg

        # --- Angle désiré ---
        dx = self.waypoint_x - self.pose.x
        dy = self.waypoint_y - self.pose.y
        theta_desired = math.atan2(dy, dx)

        # --- Erreur angulaire ---
        e = math.atan(math.tan((theta_desired - self.pose.theta) / 2))
        u = self.Kp * e

        # --- Erreur linéaire et distance ---
        e_l = self.compute_euclidean_distance()
        distance_tolerance = 0.1
        if e_l < distance_tolerance:
            v = 0.0
            is_moving = False
        else:
            v = self.Kp_linear * e_l
            is_moving = True

        # --- Publier sur cmd_vel ---
        cmd = Twist()
        cmd.linear.x = v
        cmd.angular.z = u
        self.publisher.publish(cmd)

        # --- Publier sur is_moving ---
        msg_moving = Bool()
        msg_moving.data = is_moving
        self.publisher_is_moving.publish(msg_moving)


def main(args=None):
    rclpy.init(args=args)
    node = SetWaypoint()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()