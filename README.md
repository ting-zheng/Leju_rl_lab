# Leju IsaacLab

## Overview

This project is a robotics simulation framework based on [Isaac Lab](https://github.com/isaac-sim/IsaacLab) for developing and training control policies for the **Kuavos45** bipedal robot. It provides an isolated development environment for reinforcement learning and imitation learning tasks.

**Key Features:**

- **Isolation**: Work outside the core Isaac Lab repository, keeping your development self-contained
- **Flexibility**: Configured to run as an extension in Omniverse
- **Multi-Task Support**: Includes locomotion control and motion imitation tasks
- **Terrain Variability**: Support for both flat and rough terrain training

**Keywords:** bipedal, robot, simulation, reinforcement-learning, imitation-learning, isaaclab, kuavo

## Project Structure

```
Leju_isaaclab/
├── source/Leju_isaaclab/
│   ├── Leju_isaaclab/
│   │   ├── assets/robots/     # Robot URDF and mesh files
│   │   ├── tasks/             # Task implementations
│   │   │   ├── locomotion/    # Velocity-based locomotion tasks
│   │   │   └── mimic/         # Imitation learning tasks
│   │   └── utils/             # Utility functions
│   └── config/                # Configuration files
├── scripts/
│   ├── rsl_rl/                # RSL-RL training and play scripts
│   ├── mimic/                 # Imitation learning tools
│   └── tools/                 # Development utilities
└── outputs/                   # Training outputs and logs
```

## Installation

1. **Install Isaac Lab** by following the [official installation guide](https://isaac-sim.github.io/IsaacLab/main/source/setup/installation/index.html).
   We recommend using conda for easier Python script execution.

2. **Clone this repository** separately from your Isaac Lab installation:
   ```bash
   git clone https://github.com/ting-zheng/Leju_isaaclab.git
   cd Leju_isaaclab
   ```

3. **Install the extension** in editable mode:
   ```bash
   # Use 'PATH_TO_isaaclab.sh|bat -p' instead of 'python' if Isaac Lab is not in venv/conda
   python -m pip install -e source/Leju_isaaclab
   ```
## Available Tasks

### Locomotion Tasks (Velocity-Based)

Train the robot to follow velocity commands on different terrains:

| Task ID | Description |
|---------|-------------|
| `Kuavos45-Rough-Velocity` | Velocity tracking on rough terrain with curriculum learning |
| `Kuavos45-Rough-Velocity-Play` | Play configuration for rough terrain |
| `Kuavos45-Flat-Velocity` | Velocity tracking on flat terrain |
| `Kuavos45-Flat-Velocity-Play` | Play configuration for flat terrain |

**Rewards include**: linear velocity tracking, angular velocity tracking, foot air time, energy penalty, and more.

### Imitation Tasks (Motion Mimic)

Learn from demonstration data:

| Task ID | Description |
|---------|-------------|
| `Kuavos45-Dance-1` | Imitation learning for dance motion (requires `kuavo4.npz` dataset) |
| `Kuavos45-Dance-1-Play` | Play configuration for Imitation learning |

**Features**: Reference motion tracking, action regularization, and smooth motion penalties.


## Usage

### List Available Tasks

```bash
python scripts/list_envs.py
```

### Velocity-Task
#### Training

Train a policy using PPO from RSL-RL:

```bash
python scripts/rsl_rl/train.py --task=Kuavos45-Rough-Velocity --headless
```

**Common arguments:**
- `--task`: Task name (e.g., `Kuavos45-Rough-Velocity`)
- `--headless`: Run without GUI
- `--num_envs`: Number of parallel environments (default: 4096)
- `--max_iterations`: Maximum training iterations

#### Play

Run a trained policy:

```bash
python scripts/rsl_rl/play.py --task=Kuavos45-Rough-Velocity --checkpoint=<path-to-model> --num_envs=128
```

### Imitation Learning

Convert demonstration data and replay motions:

```bash
# Convert CSV demonstrations to NPZ format
python scripts/mimic/csv_to_npz.py --input <demo.csv> --output <demo.npz>

# Replay demonstration data
python scripts/mimic/replay_npz.py --dataset <demo.npz> --task Kuavos45-Dance-1

```

#### Training

Train a policy using PPO from RSL-RL:

```bash
python scripts/rsl_rl/train.py --task=Kuavos45-Dance-1 --headless
```

**Common arguments:**
- `--task`: Task name (e.g., `Kuavos45-Rough-Velocity`)
- `--headless`: Run without GUI
- `--num_envs`: Number of parallel environments (default: 4096)
- `--max_iterations`: Maximum training iterations

#### Play

Run a trained policy:

```bash
python scripts/rsl_rl/play.py --task=Kuavos45-Dance-1-Play --checkpoint=<path-to-model> --num_envs=128
```

### Sim2Sim
Refer to [LejuLab-Deploy](https://gitee.com/leju-robot/LejuLab-Deploy)


## License

SPDX-License-Identifier: BSD-3-Clause

## Acknowledgments

Based on the Isaac Lab template by The Isaac Lab Project Developers.
Copyright (c) 2022-2026