import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
import math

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

        # Initialisation des variables
        self.pose = None
        self.waypoint_x = 7.0
        self.waypoint_y = 7.0
        self.Kp = 2.0  # Constante à tester

    def pose_callback(self, msg):
        # position actuel de la tortue
        self.pose = msg

        # angle désiré sur le waypoint
        dx = self.waypoint_x - self.pose.x
        dy = self.waypoint_y - self.pose.y
        theta_desired = math.atan2(dy, dx)  # θ_desired = atan2(yB - yA, xB - xA)

        # Erreur angulaire
        # e = arctan(tan(theta_desired - theta))
        e = math.atan(math.tan((theta_desired - self.pose.theta) / 2))

        # Commande proportionnelle
        u = self.Kp * e  # u = Kp * e

        # Message Twist et publier la commande
        cmd = Twist()
        cmd.linear.x = 1.0
        cmd.angular.z = u
        self.publisher.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = SetWaypoint()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()