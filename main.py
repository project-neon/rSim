import _robosim as robosim

field_type = 0  # 0 for Division B, 1 for Division A
n_robots_blue = 2  # number of blue robots
n_robots_yellow = 2  # number of yellow robots
time_step_ms = 25  # time step in milliseconds
# ball initial position [x, y, v_x, v_y] in meters and meter/s
ball_pos = [0.0, 0.0, 0.0, 0.0]

# robots initial positions [[x, y, angle], [x, y, angle]...], where [[id_0], [id_1]...]
# Units are meters and degrees
blue_robots_pos = [[-0.2, 0.0, 0.0], [-0.4, 0.0, 0.0]]
yellow_robots_pos = [[0.2, 0.0, 0.0], [0.4, 0.0, 0.0]]

# Init simulator
sim = robosim.VSS(
    field_type,
    n_robots_blue,
    n_robots_yellow,
    time_step_ms,
    ball_pos,
    blue_robots_pos,
    yellow_robots_pos,
)

# Get dictionary with field parameters
print("Test")
field_params = sim.get_field_params()

# Get simulator state
# Units are meters, meters/s, degrees
# states is [ball_x, ball_y, ball_z, ball_v_x, ball_v_y,
#           blue_0_x, blue_0_y, blue_0_angle, blue_0_v_x, blue_0_v_y, blue_0_v_angle,
#           blue_1_x,...
#           yellow_0_x, yellow_0_y, yellow_0_angle, yellow_0_v_x, yellow_0_v_y, yellow_0_v_angle,
#           yellow_1_x,...]
sim.get_state()

# Step simulator
# arguments are actions to robots starting from blue robos and increasing ids
# e.g. [[blue_id_0.left_wheel_speed, blue_id_0.right_wheel_speed],
#       [blue_id_1.left_wheel_speed, blue_id_1.right_wheel_speed],
#       [yellow_id_0.left_wheel_speed, yellow_id_0.right_wheel_speed],
#       [yellow_id_1.left_wheel_speed, yellow_id_1.right_wheel_speed]]
# Units are in rad/s
sim.step([[10.0, -10.0], [0.0, 0.0], [0.0, 0.0], [0.0, 0.0]])

# Reset simulator, ball and robots are positioned with same argument format as init
sim.reset(ball_pos, blue_robots_pos, yellow_robots_pos)
