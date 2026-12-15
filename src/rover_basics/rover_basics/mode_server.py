#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rover_interfaces.srv import SetMode
from std_msgs.msg import String

class mode_server(Node):
    def __init__(self):
        super().__init__("mode_server")
        self.publisher = self.create_publisher(String, '/mode', 10)
        self.service = self.create_service(SetMode, '/set_mode', self.handle_request)
        self.current_mode = "IDLE"
        self.timer = self.create_timer(10.0 , self.callback)
        self.publish_mode()

    def callback(self):
        self.publish_mode()

    def handle_request(self,request,response):
        requested_mode = request.mode
        self.current_mode = requested_mode

        response.success = True
        response.message = f"Mode changed to {self.current_mode}"

        self.get_logger().info(response.message)
        self.publish_mode()

        return response

    def publish_mode(self):
        msg = String()
        msg.data = self.current_mode
        self.publisher.publish(msg)






def main(args=None):
    rclpy.init(args=args)
    node = mode_server()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

    