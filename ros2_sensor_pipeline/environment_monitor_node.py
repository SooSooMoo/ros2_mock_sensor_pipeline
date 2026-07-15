import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String


class EnvironmentMonitorNode(Node):

    def __init__(self):
        super().__init__("environment_monitor_node")

        self.temperature = None
        self.humidity = None
        self.pressure = None

        self.create_subscription(
            Float32,
            "/sensor/temperature",
            self.temperature_callback,
            10
        )

        self.create_subscription(
            Float32,
            "/sensor/humidity",
            self.humidity_callback,
            10
        )

        self.create_subscription(
            Float32,
            "/sensor/pressure",
            self.pressure_callback,
            10
        )

        self.status_publisher = self.create_publisher(
            String,
            "/sensor/status",
            10
        )


    def temperature_callback(self, msg):
        self.temperature = msg.data
        self.display()

    def humidity_callback(self, msg):
        self.humidity = msg.data

    def pressure_callback(self, msg):
        self.pressure = msg.data

    def display(self):

        if None in (
            self.temperature,
            self.humidity,
            self.pressure,
        ):
            return

        score = 100.0

        score -= abs(self.temperature - 25.0) * 10
        score -= abs(self.humidity - 55.0)
        score -= abs(self.pressure - 1013.0) * 2

        score = max(0.0, score)

        if score >= 90:
            status = "🟢 NORMAL"
        elif score >= 70:
            status = "🟡 WARNING"
        else:
            status = "🔴 CRITICAL"

        print("\n====================================")
        print(" ROS2 Environment Monitoring System")
        print("====================================")
        print(f"Temperature : {self.temperature:.2f} °C")
        print(f"Humidity    : {self.humidity:.2f} %")
        print(f"Pressure    : {self.pressure:.2f} hPa")
        print(f"Environment Score : {score:.1f}")
        print(f"Status : {status}")
        print("====================================")

        msg = String()
        msg.data = f"Score={score:.1f}, Status={status}"
        self.status_publisher.publish(msg)

def main(args=None):

    rclpy.init(args=args)

    node = EnvironmentMonitorNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
