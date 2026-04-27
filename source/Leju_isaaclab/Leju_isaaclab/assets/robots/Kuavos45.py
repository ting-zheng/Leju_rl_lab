import isaaclab.sim as sim_utils
from isaaclab.actuators import ActuatorNetMLPCfg, DCMotorCfg, ImplicitActuatorCfg
from isaaclab.assets.articulation import ArticulationCfg
from isaaclab.utils import configclass
from isaaclab.managers import SceneEntityCfg



Kuavos45_MDP_JOINT_ORDER_CFG = SceneEntityCfg(
    "robot",
    joint_names=[
        # "waist_yaw_joint",
        "leg_l1_joint",
        "leg_l2_joint",
        "leg_l3_joint",
        "leg_l4_joint",
        "leg_l5_joint",
        "leg_l6_joint",
        "leg_r1_joint",
        "leg_r2_joint",
        "leg_r3_joint",
        "leg_r4_joint",
        "leg_r5_joint",
        "leg_r6_joint",
        "zarm_l1_joint",
        "zarm_l2_joint",
        "zarm_l3_joint",
        "zarm_l4_joint",
        "zarm_l5_joint",
        "zarm_l6_joint",
        "zarm_l7_joint",
        "zarm_r1_joint",
        "zarm_r2_joint",
        "zarm_r3_joint",
        "zarm_r4_joint",
        "zarm_r5_joint",
        "zarm_r6_joint",
        "zarm_r7_joint",
    ],
    body_names=[
        # "waist_yaw_link",
        "leg_l1_link",
        "leg_l2_link",
        "leg_l3_link",
        "leg_l4_link",
        "leg_l5_link",
        "leg_l6_link",
        "leg_r1_link",
        "leg_r2_link",
        "leg_r3_link",
        "leg_r4_link",
        "leg_r5_link",
        "leg_r6_link",
        "zarm_l1_link",
        "zarm_l2_link",
        "zarm_l3_link",
        "zarm_l4_link",
        "zarm_l5_link",
        "zarm_l6_link",
        "zarm_l7_link",
        "zarm_r1_link",
        "zarm_r2_link",
        "zarm_r3_link",
        "zarm_r4_link",
        "zarm_r5_link",
        "zarm_r6_link",
        "zarm_r7_link",
    ],
    preserve_order=True
)

@configclass
class Kuavos45ArticulationCfg(ArticulationCfg):
    """Configuration for Kuavos45 articulations."""
    preserve_joint_order: SceneEntityCfg = None
    joint_sdk_names: SceneEntityCfg = None


Kuavos45_CFG = Kuavos45ArticulationCfg(
    # spawn=sim_utils.UsdFileCfg(
    spawn=sim_utils.UrdfFileCfg(
        # usd_path="/home/teacher/zzw/zzw-Lab/Leju_isaaclab/source/Leju_isaaclab/Leju_isaaclab/assets/robots/biped_s45.usd",
        #For Urdf
        fix_base=False,
        merge_fixed_joints=True,
        replace_cylinders_with_capsules=False,
        asset_path="/home/teacher/zzw/zzw-Lab/Leju_isaaclab/source/Leju_isaaclab/Leju_isaaclab/assets/robots/kuavo_s45/biped_s45.urdf",
        # joint_drive=None,  # 使用 actuators 配置关节驱动，不使用 URDF 默认设置
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=8, solver_velocity_iteration_count=4
        ),
        #For Urdf
        joint_drive=sim_utils.UrdfConverterCfg.JointDriveCfg(
            gains=sim_utils.UrdfConverterCfg.JointDriveCfg.PDGainsCfg(stiffness=0, damping=0)
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 0.9),
        joint_pos={
            "leg_[l,r]1_joint": 0.0,
            "leg_[l,r]2_joint": 0.0,
            "leg_[l,r]3_joint": -0.2,
            "leg_[l,r]4_joint": 0.5,
            "leg_[l,r]5_joint": -0.3,
            "leg_[l,r]6_joint": 0.0,
            "zarm_.*_joint": 0.0,
        },
        joint_vel={".*": 0.0},
    ),
    soft_joint_pos_limit_factor=0.9,
    actuators={
        "robot":ImplicitActuatorCfg(
            joint_names_expr = [
                "leg_.*",
                "zarm_.*"
            ],
            effort_limit_sim={
                "leg_[l,r]1_joint": 180.0,
                "leg_[l,r]2_joint": 100.0,
                "leg_[l,r]3_joint": 100.0,
                "leg_[l,r]4_joint": 180.0,
                # "leg_[l,r]5_joint": 36.0,
                "leg_[l,r]5_joint": 72.0,
                "leg_[l,r]6_joint": 36.0,

                "zarm_[l,r]1_joint": 100.0,
                "zarm_[l,r]2_joint": 50.0,
                # "zarm_[l,r]3_joint": 39.0,
                "zarm_[l,r]3_joint": 36.0,
                "zarm_[l,r]4_joint": 50.0,
                "zarm_[l,r]5_joint": 12.0,
                "zarm_[l,r]6_joint": 12.0,
                "zarm_[l,r]7_joint": 12.0,
            },
            # velocity_limit_sim={
            #     "leg_[l,r]1_joint": 23.55,
            #     "leg_[l,r]2_joint": 41.34,
            #     "leg_[l,r]3_joint": 41.34,
            #     "leg_[l,r]4_joint": 23.55,
            #     "leg_[l,r]5_joint": 23.02,
            #     "leg_[l,r]6_joint": 23.02,

            #     "zarm_[l,r]1_joint": 41.34,
            #     "zarm_[l,r]2_joint": 19.15,
            #     "zarm_[l,r]3_joint": 18.84,
            #     "zarm_[l,r]4_joint": 18.84,
            #     "zarm_[l,r]5_joint": 12.67,
            #     "zarm_[l,r]6_joint": 12.67,
            #     "zarm_[l,r]7_joint": 12.67,
            # },

            # velocity_limit_sim={
            #     "leg_[l,r]1_joint": 14.0,
            #     "leg_[l,r]2_joint": 23.0,
            #     "leg_[l,r]3_joint": 23.0,
            #     "leg_[l,r]4_joint": 14.0,
            #     "leg_[l,r]5_joint": 10.0,
            #     "leg_[l,r]6_joint": 10.0,

            #     "zarm_[l,r]1_joint": 23.0,
            #     "zarm_[l,r]2_joint": 23.0,
            #     "zarm_[l,r]3_joint": 23.0,
            #     "zarm_[l,r]4_joint": 23.0,
            #     "zarm_[l,r]5_joint": 23.0,
            #     "zarm_[l,r]6_joint": 23.0,
            #     "zarm_[l,r]7_joint": 23.0,
            # },
            stiffness={
                "leg_[l,r]1_joint": 100.0,
                "leg_[l,r]2_joint": 100.0,
                "leg_[l,r]3_joint": 100.0,
                "leg_[l,r]4_joint": 150.0,
                "leg_[l,r]5_joint": 40.0,
                "leg_[l,r]6_joint": 40.0,

                "zarm_[l,r]1_joint": 30.0,
                "zarm_[l,r]2_joint": 30.0,
                "zarm_[l,r]3_joint": 30.0,
                "zarm_[l,r]4_joint": 20.0,
                "zarm_[l,r]5_joint": 10.0,
                "zarm_[l,r]6_joint": 10.0,
                "zarm_[l,r]7_joint": 10.0,
            },
            damping={
                "leg_[l,r]1_joint": 4.0,
                "leg_[l,r]2_joint": 4.0,
                "leg_[l,r]3_joint": 4.0,
                "leg_[l,r]4_joint": 8.0,
                "leg_[l,r]5_joint": 4.0,
                "leg_[l,r]6_joint": 4.0,

                "zarm_[l,r]1_joint": 3.0,
                "zarm_[l,r]2_joint": 3.0,
                "zarm_[l,r]3_joint": 3.0,
                "zarm_[l,r]4_joint": 3.0,
                "zarm_[l,r]5_joint": 3.0,
                "zarm_[l,r]6_joint": 3.0,
                "zarm_[l,r]7_joint": 3.0,
            },
            armature={
                "leg_[l,r]1_joint": 0.05,
                "leg_[l,r]2_joint": 0.025,
                "leg_[l,r]3_joint": 0.025,
                "leg_[l,r]4_joint": 0.05,
                "leg_[l,r]5_joint": 0.05,
                "leg_[l,r]6_joint": 0.05,
                
                "zarm_[l,r]1_joint": 0.025,
                "zarm_[l,r]2_joint": 0.02,
                "zarm_[l,r]3_joint": 0.02,
                "zarm_[l,r]4_joint": 0.02,
                "zarm_[l,r]5_joint": 0.01,
                "zarm_[l,r]6_joint": 0.01,
                "zarm_[l,r]7_joint": 0.01,
            },
            # armature={
            #     "leg_[l,r]1_joint": 0.12,
            #     "leg_[l,r]2_joint": 0.0508,
            #     "leg_[l,r]3_joint": 0.0508,
            #     "leg_[l,r]4_joint": 0.12,
            #     "leg_[l,r]5_joint": 0.05,
            #     "leg_[l,r]6_joint": 0.05,
                
            #     "zarm_[l,r]1_joint": 0.12,
            #     "zarm_[l,r]2_joint": 0.05,
            #     "zarm_[l,r]3_joint": 0.05,
            #     "zarm_[l,r]4_joint": 0.05,
            #     "zarm_[l,r]5_joint": 0.05,
            #     "zarm_[l,r]6_joint": 0.05,
            #     "zarm_[l,r]7_joint": 0.05,
            # },
        ),
    },
    preserve_joint_order = Kuavos45_MDP_JOINT_ORDER_CFG
)



Kuavos45_Mimic_CFG = Kuavos45ArticulationCfg(
    # spawn=sim_utils.UsdFileCfg(
    spawn=sim_utils.UrdfFileCfg(
        # usd_path="/home/teacher/zzw/zzw-Lab/Leju_isaaclab/source/Leju_isaaclab/Leju_isaaclab/assets/robots/biped_s45.usd",
        #For Urdf
        fix_base=False,
        merge_fixed_joints=True,
        replace_cylinders_with_capsules=False,
        asset_path="/home/teacher/zzw/zzw-Lab/Leju_isaaclab/source/Leju_isaaclab/Leju_isaaclab/assets/robots/kuavo_s45/biped_s45.urdf",
        activate_contact_sensors=True,
        rigid_props=sim_utils.RigidBodyPropertiesCfg(
            disable_gravity=False,
            retain_accelerations=False,
            linear_damping=0.0,
            angular_damping=0.0,
            max_linear_velocity=1000.0,
            max_angular_velocity=1000.0,
            max_depenetration_velocity=1.0,
        ),
        articulation_props=sim_utils.ArticulationRootPropertiesCfg(
            enabled_self_collisions=True, solver_position_iteration_count=8, solver_velocity_iteration_count=4
        ),
       #For Urdf
        joint_drive=sim_utils.UrdfConverterCfg.JointDriveCfg(
            gains=sim_utils.UrdfConverterCfg.JointDriveCfg.PDGainsCfg(stiffness=0, damping=0)
        ),
    ),
    init_state=ArticulationCfg.InitialStateCfg(
        pos=(0.0, 0.0, 0.9),
        joint_pos={
            "leg_[l,r]1_joint": 0.0,
            "leg_[l,r]2_joint": 0.0,
            "leg_[l,r]3_joint": -0.2,
            "leg_[l,r]4_joint": 0.5,
            "leg_[l,r]5_joint": -0.3,
            "leg_[l,r]6_joint": 0.0,
            "zarm_.*_joint": 0.0,
        },
        joint_vel={".*": 0.0},
    ),
    soft_joint_pos_limit_factor=0.9,
    actuators={
        "robot":ImplicitActuatorCfg(
            joint_names_expr = [
                "leg_.*",
                "zarm_.*"
            ],
            effort_limit_sim={
                "leg_[l,r]1_joint": 180.0,
                "leg_[l,r]2_joint": 100.0,
                "leg_[l,r]3_joint": 100.0,
                "leg_[l,r]4_joint": 180.0,
                # "leg_[l,r]5_joint": 36.0,
                "leg_[l,r]5_joint": 72.0,
                "leg_[l,r]6_joint": 36.0,

                "zarm_[l,r]1_joint": 100.0,
                "zarm_[l,r]2_joint": 50.0,
                # "zarm_[l,r]3_joint": 39.0,
                "zarm_[l,r]3_joint": 36.0,
                "zarm_[l,r]4_joint": 50.0,
                "zarm_[l,r]5_joint": 12.0,
                "zarm_[l,r]6_joint": 12.0,
                "zarm_[l,r]7_joint": 12.0,
            },
            velocity_limit_sim={
                "leg_[l,r]1_joint": 23.55,
                "leg_[l,r]2_joint": 41.34,
                "leg_[l,r]3_joint": 41.34,
                "leg_[l,r]4_joint": 23.55,
                "leg_[l,r]5_joint": 23.02,
                "leg_[l,r]6_joint": 23.02,

                "zarm_[l,r]1_joint": 41.34,
                "zarm_[l,r]2_joint": 19.15,
                "zarm_[l,r]3_joint": 18.84,
                "zarm_[l,r]4_joint": 18.84,
                "zarm_[l,r]5_joint": 12.67,
                "zarm_[l,r]6_joint": 12.67,
                "zarm_[l,r]7_joint": 12.67,
            },
            stiffness={
                "leg_[l,r]1_joint": 100.0,
                "leg_[l,r]2_joint": 100.0,
                "leg_[l,r]3_joint": 100.0,
                "leg_[l,r]4_joint": 150.0,
                "leg_[l,r]5_joint": 40.0,
                "leg_[l,r]6_joint": 40.0,

                "zarm_[l,r]1_joint": 30.0,
                "zarm_[l,r]2_joint": 30.0,
                "zarm_[l,r]3_joint": 30.0,
                "zarm_[l,r]4_joint": 20.0,
                "zarm_[l,r]5_joint": 10.0,
                "zarm_[l,r]6_joint": 10.0,
                "zarm_[l,r]7_joint": 10.0,
            },
            damping={
                "leg_[l,r]1_joint": 4.0,
                "leg_[l,r]2_joint": 4.0,
                "leg_[l,r]3_joint": 4.0,
                "leg_[l,r]4_joint": 8.0,
                "leg_[l,r]5_joint": 4.0,
                "leg_[l,r]6_joint": 4.0,

                "zarm_[l,r]1_joint": 3.0,
                "zarm_[l,r]2_joint": 3.0,
                "zarm_[l,r]3_joint": 3.0,
                "zarm_[l,r]4_joint": 3.0,
                "zarm_[l,r]5_joint": 3.0,
                "zarm_[l,r]6_joint": 3.0,
                "zarm_[l,r]7_joint": 3.0,
            },
            armature={
                "leg_[l,r]1_joint": 0.05,
                "leg_[l,r]2_joint": 0.025,
                "leg_[l,r]3_joint": 0.025,
                "leg_[l,r]4_joint": 0.05,
                "leg_[l,r]5_joint": 0.05,
                "leg_[l,r]6_joint": 0.05,
                
                "zarm_[l,r]1_joint": 0.025,
                "zarm_[l,r]2_joint": 0.02,
                "zarm_[l,r]3_joint": 0.02,
                "zarm_[l,r]4_joint": 0.02,
                "zarm_[l,r]5_joint": 0.01,
                "zarm_[l,r]6_joint": 0.01,
                "zarm_[l,r]7_joint": 0.01,
            },
        ),

    },
    preserve_joint_order = Kuavos45_MDP_JOINT_ORDER_CFG,
    joint_sdk_names=[
        "leg_l1_joint",
        "leg_l2_joint",
        "leg_l3_joint",
        "leg_l4_joint",
        "leg_l5_joint",
        "leg_l6_joint",
        "leg_r1_joint",
        "leg_r2_joint",
        "leg_r3_joint",
        "leg_r4_joint",
        "leg_r5_joint",
        "leg_r6_joint",

        "zarm_l1_joint",
        "zarm_l2_joint",
        "zarm_l3_joint",
        "zarm_l4_joint",
        "zarm_l5_joint",
        "zarm_l6_joint",
        "zarm_l7_joint",
        "zarm_r1_joint",
        "zarm_r2_joint",
        "zarm_r3_joint",
        "zarm_r4_joint",
        "zarm_r5_joint",
        "zarm_r6_joint",
        "zarm_r7_joint",
    ]
)

