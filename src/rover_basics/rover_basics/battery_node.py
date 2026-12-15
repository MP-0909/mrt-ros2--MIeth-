#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32

class battery_node(Node):

    def __init__(self):
        super().__init__("battery_node")
        self.i = 0
        self.battery_level = 100.0
        self.declare_parameter("drain_rate", 0.1)
        self.publisher = self.create_publisher(Float32, '/battery' , 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        

    def timer_callback(self):
        msg = Float32()
        msg.data = self.battery_level
        drain_rate = self.get_parameter('drain_rate').value
        battery_decrease = self.i*drain_rate*0.5
        if battery_decrease.is_integer():
            self.battery_level-= battery_decrease
            msg.data = self.battery_level
            self.i=0
        self.publisher.publish(msg)
        self.i+=1
        
        
        

def main(args=None):
    rclpy.init(args=args)
    node = battery_node()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

    