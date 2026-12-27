import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster


class OdomToTf(Node):

    def __init__(self):
        super().__init__('odom_tf_broadcaster')
        # tool that publishes on /tf
        self.tf_broadcaster = TransformBroadcaster(self)
        # call odom_callback for every message on /odom
        self.subscription = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10)

    def odom_callback(self, msg):
        t = TransformStamped()
        # time stamp OF THE ODOM MESSAGE
        t.header.stamp = msg.header.stamp
        t.header.frame_id = 'odom'              # parent
        t.child_frame_id = 'base_footprint'     # child
        # position: copy from the odometry message
        t.transform.translation.x = msg.pose.pose.position.x
        t.transform.translation.y = msg.pose.pose.position.y
        t.transform.translation.z = msg.pose.pose.position.z
        # orientation: the quaternion can be copied directly
        t.transform.rotation = msg.pose.pose.orientation
        self.tf_broadcaster.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)
    node = OdomToTf()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
