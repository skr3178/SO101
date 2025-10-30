## Action Space
The action space consists of 6 dimensions:
- Arm Actions (5 dimensions): Joint position control for the SO101 robot arm
- Shoulder_Rotation (scale: 0.5)
- Shoulder_Pitch (scale: 0.5)
Elbow (scale: 0.5)
Wrist_Pitch (scale: 0.5)
Wrist_Roll (scale: 0.5)
Gripper Action (1 dimension): Binary joint position control
Gripper: Open command (0.698 rad) or Close command (0.362 rad)
Control Type: Position control with scaling factor of 0.5 for arm joints and binary control for gripper.

## Observation Space
The observation space consists of 17 dimensions (all concatenated):
Joint Positions (5 dimensions): joint_pos_rel - Relative joint positions w.r.t. default positions
5 arm joints: Shoulder_Rotation, Shoulder_Pitch, Elbow, Wrist_Pitch, Wrist_Roll
Joint Velocities (5 dimensions): joint_vel_rel - Relative joint velocities w.r.t. default velocities
5 arm joints: Same as above
Object Position (3 dimensions): object_position_in_robot_root_frame - Cube position relative to robot base
3D position: [x, y, z] in robot's root frame
Target Position (3 dimensions): generated_commands - Target end-effector position
3D position: [x, y, z] target for the "Fixed_Gripper" end-effector
Last Actions (6 dimensions): last_action - Previous action taken
5 arm actions + 1 gripper action

## Reward Function
The reward function consists of 6 terms:
Reaching Object (weight: 1.0)
object_ee_distance with std=0.1
Rewards getting end-effector close to the cube
Lifting Object (weight: 15.0)
object_is_lifted with minimal_height=0.04m
Binary reward (1.0 or 0.0) when cube is lifted above 4cm
Object Goal Tracking (weight: 16.0)
object_goal_distance with std=0.3, minimal_height=0.04m
Rewards moving lifted cube toward target position
Fine-grained Goal Tracking (weight: 5.0)
object_goal_distance with std=0.05, minimal_height=0.04m
More precise tracking reward with tighter tolerance
Action Rate Penalty (weight: -1e-4)
action_rate_l2 - Penalizes large action changes
Joint Velocity Penalty (weight: -1e-4)
joint_vel_l2 - Penalizes high joint velocities

## Task Details
Robot: SO101 manipulator with 5-DOF arm + 1-DOF gripper
Object: Scaled cube (0.267x scale) positioned at [0.12, 0, 0.055]m
Goal: Lift cube and move it to randomly generated target positions
Episode Length: 5.0 seconds
Control Frequency: 50Hz (decimation=2, dt=0.01s)
Termination: Timeout or if cube drops below -0.05m height
The task uses position control for the arm joints and binary position control for the gripper, with the main objective being to successfully lift and manipulate the cube to target positions.


### For Franka default after training for quite a number of steps, the model was saved. 

```
python3 scripts/reinforcement_learning/skrl/play.py \
  --task Isaac-Lift-Cube-Franka-v0 \
  --checkpoint /workspace/isaaclab/logs/skrl/franka_lift/2025-09-01_05-50-10_ppo_torch/checkpoints/best_agent.pt \
  --num_envs 1 \
  --headless \
  --video \
  --video_length 1200 \
  --enable_cameras
```

  The eval/play model was recorded and saved at" /workspace/isaaclab/logs/skrl/franka_lift/2025-09-01_05-50-10_ppo_torch/videos/play/

  Following were the reward metrics: Reward metrics:
Final mean reward: -7.411
Max reward: 4.118
Min reward: -52.118
Training steps: 93

Overall Performance:
Final Mean Reward: -7.411 (at training step 93)
Best Reward Achieved: 4.118 (peak performance)
Worst Reward: -52.118 (early training struggles)
Training Progress: 93 training steps completed

Lifting Object Reward (0.050): This is the most important metric! The robot successfully learned to lift the cube.
Reaching Object (0.003): Robot can approach and locate the cube.
Goal Tracking (0.004): Robot can follow target positions.
Low Penalties: Robot learned smooth, controlled movements.


### For SO101 default after training for quite a number of steps, the model was saved.

python3 scripts/reinforcement_learning/skrl/play.py \
  --task Isaac-Lift-Cube-Franka-v0 \
  --checkpoint /workspace/isaaclab/logs/skrl/franka_lift/2025-09-01_05-50-10_ppo_torch/checkpoints/best_agent.pt \
  --num_envs 1 \
  --headless \
  --video \
  --video_length 1200 \
  --enable_cameras



python3 scripts/reinforcement_learning/skrl/play.py \
--task Isaac-Lift-Cube-So101-v0 \
--num_envs 1 \
--headless \
--video \
--video_length 1200 \
--checkpoint /workspace/isaaclab/logs/skrl/franka_lift/2025-09-01_05-36-39_ppo_torch/checkpoints/best_agent.pt \
--enable_cameras