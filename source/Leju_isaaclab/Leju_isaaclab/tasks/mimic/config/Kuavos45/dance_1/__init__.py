import gymnasium as gym

gym.register(
    id="Kuavos45-Mimic-Dance-1",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    disable_env_checker=True,
    kwargs={
        "env_cfg_entry_point": f"{__name__}.tracking_env_cfg:Kuavos45MimicEnvCfg",
        "rsl_rl_cfg_entry_point": f"Leju_isaaclab.tasks.mimic.agents.rsl_rl_ppo_cfg:Kuavos45MimicPPoRunnerCfg",
    },
)

gym.register(
    id="Kuavos45-Mimic-Dance-1-Play",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    disable_env_checker=True,
    kwargs={
        "env_cfg_entry_point": f"{__name__}.tracking_env_cfg:Kuavos45MimicPlayEnvCfg",
        "rsl_rl_cfg_entry_point": f"Leju_isaaclab.tasks.mimic.agents.rsl_rl_ppo_cfg:Kuavos45MimicPPoRunnerCfg",
    },
)