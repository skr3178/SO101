# Copyright (c) 2022-2025, The Isaac Lab Project Developers (https://github.com/isaac-sim/IsaacLab/blob/main/CONTRIBUTORS.md).
# All rights reserved.
#
# SPDX-License-Identifier: BSD-3-Clause

"""Configuration for the LeRobot SO101 manipulator.

The following configurations are available:

* :obj:`SO101_CFG`: LeRobot SO101 manipulator with standard configuration
* :obj:`SO101_HIGH_PD_CFG`: LeRobot SO101 manipulator with stiffer PD control

Reference: https://github.com/lerobots/so101
"""

import isaaclab.sim as sim_utils
from isaaclab.actuators import ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg
from isaaclab.utils.assets import ISAACLAB_NUCLEUS_DIR

##
# Configuration
##

SO101_CFG = ArticulationCfg(
    spawn=sim_utils.UsdFileCfg(
        # usd_path=f"{ISAACLAB_NUCLEUS_DIR}/Robots/LeRobot/so101_instanceable.usd",
        # usd_path="/workspace/isaaclab/leisaac-0.1.0/assets/robots/so101_follower.usd",
        usd_path="/workspace/isaaclab/source/isaaclab_assets/isaaclab_assets/robots/so_100.usd",
        activate_contact_sensors=False,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            max_depenetration_velocity=5.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=8, solver_velocity_iteration_count=0
        ),
        # collision_props=sim_utils.CollisionPropertiesCfg(contact_offset=0.005, rest_offset=0.0),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        joint_pos={
            "Shoulder_Rotation": 0.0,  # Set to middle of range
            "Shoulder_Pitch": 0.0,     # Set to middle of range
            "Elbow": 0.0,              # Set to middle of range
            "Wrist_Pitch": 0.0,        # Set to middle of range
            "Wrist_Roll": 0.0,         # Set to middle of range
            "Gripper": 0.362,          # Set to middle of range (0.026 + 0.698) / 2
        },
    ),
    actuators={
        "so101_arm": ImplicitActuatorCfg(
            joint_names_expr=["Shoulder_Rotation", "Shoulder_Pitch", "Elbow", "Wrist_Pitch", "Wrist_Roll"],
            effort_limit_sim=10.0,
            velocity_limit_sim=10.0,
            stiffness=17.8,
            damping=0.60,
        ),
        "so101_gripper": ImplicitActuatorCfg(
            joint_names_expr=["Gripper"],
            effort_limit_sim=10.0,
            velocity_limit_sim=10.0,
            stiffness=17.8,
            damping=0.60,
        ),
    },
    soft_joint_pos_limit_factor=1.0,
)
"""Configuration of LeRobot SO101 manipulator."""


SO101_HIGH_PD_CFG = SO101_CFG.copy()
SO101_HIGH_PD_CFG.spawn.rigid_props.disable_gravity = True
SO101_HIGH_PD_CFG.actuators["so101_arm"].stiffness = 50.0
SO101_HIGH_PD_CFG.actuators["so101_arm"].damping = 2.0
SO101_HIGH_PD_CFG.actuators["so101_gripper"].stiffness = 50.0
SO101_HIGH_PD_CFG.actuators["so101_gripper"].damping = 2.0
"""Configuration of LeRobot SO101 manipulator with stiffer PD control.

This configuration is useful for task-space control using differential IK.
"""


# Joint limits for SO101 manipulator (in radians, based on actual USD file)
SO101_JOINT_LIMITS = {
    "Shoulder_Rotation": (-1.92, 1.92),        # radians (-110.0, 110.0 degrees)
    "Shoulder_Pitch": (-1.75, 1.75),           # radians (-100.0, 100.0 degrees)
    "Elbow": (-1.75, 1.57),                    # radians (-100.0, 90.0 degrees)
    "Wrist_Pitch": (-1.66, 1.66),              # radians (-95.0, 95.0 degrees)
    "Wrist_Roll": (-0.087, 0.087),             # radians (-5.0, 5.0 degrees)
    "Gripper": (0.026, 0.698),                 # radians (1.5, 40.0 degrees)
}
"""Joint limits for the SO101 manipulator in radians."""
