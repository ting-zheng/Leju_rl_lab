# Leju IsaacLab

## 概述

本项目是基于 [Isaac Lab](https://github.com/isaac-sim/IsaacLab) 的机器人仿真框架，用于开发和训练 **Kuavos45** 双足机器人的控制策略。它为强化学习和模仿学习任务提供了一个独立的开发环境。

**主要特性：**

- **环境隔离**：在 Isaac Lab 核心仓库之外进行开发，保持开发环境的独立性
- **灵活配置**：配置为 Omniverse 的扩展，方便运行
- **多任务支持**：包含运动控制与动作模仿任务
- **地形多变**：支持平地和崎岖地形训练

**关键词**：双足，机器人，仿真，强化学习，模仿学习，isaaclab，kuavo

## 项目结构
```
Leju_isaaclab/
├── source/Leju_isaaclab/
│   ├── Leju_isaaclab/
│   │   ├── assets/robots/     机器人 URDF 和网格文件
│   │   ├── tasks/             任务实现
│   │   │   ├── locomotion/    基于速度的运动任务
│   │   │   └── mimic/         模仿学习任务
│   │   └── utils/             工具函数
│   └── config/                配置文件
├── scripts/
│   ├── rsl_rl/                RSL-RL 训练和测试脚本
│   ├── mimic/                 模仿学习工具
│   └── tools/                 开发工具
└── outputs/                   训练输出和日志
```

## 安装

1. **安装 Isaac Lab**，请参照[官方安装指南](https://isaac-sim.github.io/IsaacLab/main/source/setup/installation/index.html)。建议使用 conda 以便更轻松地执行 Python 脚本。

2. **单独克隆本仓库**（不要放在 Isaac Lab 安装目录内）：
   ```bash
   git clone https://github.com/ting-zheng/Leju_isaaclab.git
   cd Leju_isaaclab
   ```

3. 以可编辑模式安装扩展：
   ```bash
   如果 Isaac Lab 不在 venv/conda 中，请使用 'PATH_TO_isaaclab.sh|bat -p' 代替 'python'
   python -m pip install -e source/Leju_isaaclab
   ```

## 可用任务

### 运动任务（基于速度）

在不同地形上训练机器人跟随速度指令：

| 任务ID | 描述 |
|---------|-------------|
| `Kuavos45-Rough-Velocity` | 在崎岖地形上使用课程学习进行速度跟踪 |
| `Kuavos45-Rough-Velocity-Play` | 崎岖地形的测试配置 |
| `Kuavos45-Flat-Velocity` | 在平地上的速度跟踪 |
| `Kuavos45-Flat-Velocity-Play` | 平地的测试配置 |

**奖励包括**：线速度跟踪、角速度跟踪、脚部空中时间、能量惩罚等。

### 模仿任务（动作模仿）

从演示数据中学习：

| 任务ID | 描述 |
|---------|-------------|
| `Kuavos45-Dance-1` | 舞蹈动作的模仿学习（需要 kuavo4.npz 数据集） |
| `Kuavos45-Dance-1-Play` | 模仿学习的测试配置 |

**特点**：参考运动跟踪、动作正则化、平滑运动惩罚。

## 使用方法

### 列出可用任务

```bash
python scripts/list_envs.py
```

### 运动任务

#### 训练

使用 RSL-RL 的 PPO 算法进行训练：

```bash
python scripts/rsl_rl/train.py --task=Kuavos45-Rough-Velocity --headless
```

**常用参数**：
- --task：任务名称（例如 Kuavos45-Rough-Velocity）
- --headless：无界面运行
- --num_envs：并行环境数量（默认：4096）
- --max_iterations：最大训练迭代次数

#### 测试

运行训练好的策略：

```bash
python scripts/rsl_rl/play.py --task=Kuavos45-Rough-Velocity --checkpoint=<模型路径> --num_envs=128
```

### 模仿学习

转换演示数据并重放动作：

将 CSV 演示数据转换为 NPZ 格式

```bash
python scripts/mimic/csv_to_npz.py --input <演示文件.csv> --output <输出文件.npz>
```

重放演示数据

```bash
python scripts/mimic/replay_npz.py --dataset <演示文件.npz> --task Kuavos45-Dance-1
```

#### 训练

使用 RSL-RL 的 PPO 算法进行训练：

```bash
python scripts/rsl_rl/train.py --task=Kuavos45-Dance-1 --headless
```

常用参数：
- --task：任务名称（例如 Kuavos45-Rough-Velocity）
- --headless：无界面运行
- --num_envs：并行环境数量（默认：4096）
- --max_iterations：最大训练迭代次数

#### 测试

运行训练好的策略：

```bash
python scripts/rsl_rl/play.py --task=Kuavos45-Dance-1-Play --checkpoint=<模型路径> --num_envs=128
```

### 仿真到真实

请参考 [LejuLab-Deploy](https://gitee.com/leju-robot/LejuLab-Deploy)

## 许可证

SPDX-License-Identifier: BSD-3-Clause

## 致谢

基于 Isaac Lab 项目开发者的 Isaac Lab 模板。
版权所有 (c) 2022-2026