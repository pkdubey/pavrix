"""Example: RoboticsAgent control."""
import pavrix

if __name__ == "__main__":
    robot = pavrix.agents.RoboticsAgent(robot_model="ur5")
    plan = robot.plan("pick red cup and place on shelf")
    print(robot.execute(plan))
