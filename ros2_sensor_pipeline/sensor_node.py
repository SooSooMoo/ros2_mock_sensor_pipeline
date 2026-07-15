import random

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32


class SensorNode(Node):

    def __init__(self):
        super().__init__("sensor_node")

        self.temperature_pub = self.create_publisher(
            Float32,
            "/sensor/temperature",
            10
        )

        self.humidity_pub = self.create_publisher(
            Float32,
            "/sensor/humidity",
            10
        )   

        self.pressure_pub = self.create_publisher(
            Float32,
            "/sensor/pressure",
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.publish_temperature
        )

    def publish_temperature(self):

    	temperature = Float32()
    	humidity = Float32()
    	pressure = Float32()

    	temperature.data = random.uniform(24.0, 26.0)
    	humidity.data = random.uniform(45.0, 65.0)
    	pressure.data = random.uniform(1008.0, 1016.0)

    	self.temperature_pub.publish(temperature)
    	self.humidity_pub.publish(humidity)
    	self.pressure_pub.publish(pressure)

    	self.get_logger().info(
        	"\n"
        	"==============================\n"
        	" ROS2 Sensor Environment\n"
        	"==============================\n"
        	f"Temperature : {temperature.data:.2f} °C\n"
        	f"Humidity    : {humidity.data:.2f} %\n"
        	f"Pressure    : {pressure.data:.2f} hPa\n"
        	"------------------------------"
    	)

def main(args=None):
    rclpy.init(args=args)

    node = SensorNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
