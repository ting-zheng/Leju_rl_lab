# Copyright (c) 2024-2026 Ziqi Fan
# SPDX-License-Identifier: Apache-2.0

from isaaclab.utils import configclass

from .rough_env_cfg import Kuavos45RoughEnvCfg
from Leju_isaaclab.assets.robots.Kuavos45 import Kuavos45_CFG


@configclass
class Kuavos45FlatEnvCfg(Kuavos45RoughEnvCfg):
    def __post_init__(self):
        # post init of parent
        super().__post_init__()

        # change terrain to flat
        self.scene.terrain.terrain_type = "plane"
        self.scene.terrain.terrain_generator = None
        # no height scan
        self.scene.height_scanner = None
        # no terrain curriculum
        self.curriculum.terrain_levels = None
        # reduce feet_air_time weight to prevent instability (robot was keeping feet in air too much)
        self.rewards.feet_air_time.weight = 0.5
        # self.rewards.lin_vel_z_l2.weight = -0.2


class Kuavos45PlayFlatEnvCfg(Kuavos45FlatEnvCfg):
    def __post_init__(self) -> None:
        # post init of parent
        super().__post_init__()

        # make a smaller scene for play
        self.scene.num_envs = 4
        self.scene.env_spacing = 2.5
        self.episode_length_s = 1e9
        
        self.observations.policy.enable_corruption = False
        self.observations.critic.enable_corruption = False

        self.events.physics_material = None
        self.events.add_joint_default_pos.params ={
            "asset_cfg": Kuavos45_CFG.preserve_joint_order,
            "pos_distribution_params": (-0.0, 0.0),
            "operation": "add",
        }
        self.events.add_base_mass = None
        self.events.base_com = None
        self.events.reset_base = None
        self.events.reset_robot_joints = None
        self.events.push_robot = None

        self.commands.base_velocity.ranges.lin_vel_x = (-1.0, 1.0)
        self.commands.base_velocity.ranges.lin_vel_y = (-0.5, 0.5)
        self.commands.base_velocity.ranges.ang_vel_z = (-1.0, 1.0)
        self.commands.base_velocity.ranges.heading = (-0, 0)

        self.commands.base_velocity.rel_standing_envs = 0.0
        self.commands.base_velocity.heading_command = True