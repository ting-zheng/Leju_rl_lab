#!/usr/bin/env python3
"""Check PyTorch model input/output dimensions.

Usage:
    python pt_dim.py --pt_path /path/to/your_model.pt
    python pt_dim.py --pt_path /path/to/your_model.pth
"""

import argparse
import torch
from pathlib import Path


def parse_tensor_shape(tensor):
    """Parse tensor shape and return readable format."""
    if hasattr(tensor, 'shape'):
        return list(tensor.shape)
    elif hasattr(tensor, 'size'):
        return list(tensor.size())
    return str(tensor)


def check_pt_model(pt_path):
    """Check PyTorch (.pt/.pth) model dimensions."""
    print(f"\n{'='*60}")
    print(f"Checking PyTorch model: {pt_path}")
    print(f"{'='*60}\n")

    # Load model
    try:
        checkpoint = torch.load(pt_path, map_location='cpu')
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return

    # Handle different checkpoint formats
    model = None
    if isinstance(checkpoint, dict):
        # RSL-RL format
        if 'model_state_dict' in checkpoint:
            print("📦 Format: RSL-RL checkpoint")
            actor_state_dict = checkpoint.get('actor_state_dict', {})
            critic_state_dict = checkpoint.get('critic_state_dict', {})

            print(f"\n📋 Checkpoint keys: {list(checkpoint.keys())}")
            print(f"   - actor_state_dict: {len(actor_state_dict)} keys" if actor_state_dict else "   - actor_state_dict: (empty)")
            print(f"   - critic_state_dict: {len(critic_state_dict)} keys" if critic_state_dict else "   - critic_state_dict: (empty)")

            # Try to extract model class if available
            if 'class_name' in checkpoint:
                print(f"   - class_name: {checkpoint['class_name']}")

        # Isaac Lab / Hydra export format
        elif 'actor' in checkpoint or 'critic' in checkpoint:
            print("📦 Format: Isaac Lab checkpoint")

            if 'actor' in checkpoint:
                actor = checkpoint['actor']
                print(f"\n🎭 Actor:")
                if hasattr(actor, 'input_dims'):
                    print(f"   - input_dims:  {actor.input_dims}")
                if hasattr(actor, 'output_dims'):
                    print(f"   - output_dims: {actor.output_dims}")
                if hasattr(actor, 'net') and hasattr(actor.net, 'input_dim'):
                    print(f"   - net.input_dim:  {actor.net.input_dim}")
                    print(f"   - net.output_dim: {actor.net.output_dim}")

            if 'critic' in checkpoint:
                critic = checkpoint['critic']
                print(f"\n🎯 Critic:")
                if hasattr(critic, 'input_dims'):
                    print(f"   - input_dims:  {critic.input_dims}")
                if hasattr(critic, 'output_dims'):
                    print(f"   - output_dims: {critic.output_dims}")

        # Simple state dict
        elif any(k.startswith('actor.') or k.startswith('net.') for k in checkpoint.keys()):
            print("📦 Format: Simple state dict")

            # Try to infer input/output dims from layer shapes
            print(f"\n🔍 Analyzing layer shapes (first 10 keys):")
            for i, (k, v) in enumerate(list(checkpoint.items())[:10]):
                if hasattr(v, 'shape'):
                    print(f"   - {k}: {list(v.shape)}")

        else:
            print("📦 Format: Unknown dict format")
            print(f"📋 Keys: {list(checkpoint.keys())[:20]}")

    else:
        print("📦 Format: Direct model object")
        model = checkpoint

    # Try to infer dimensions from state dict
    if isinstance(checkpoint, dict):
        state_dict = checkpoint.get('model_state_dict', {}) or checkpoint.get('actor', {})

        if state_dict:
            print(f"\n🔍 Analyzing {len(state_dict)} state dict keys...")

            # Look for common patterns to infer input/output dims
            actor_weight_keys = [k for k in state_dict.keys() if 'actor' in k.lower() and 'weight' in k.lower()]
            net_weight_keys = [k for k in state_dict.keys() if 'weight' in k.lower()]

            if actor_weight_keys:
                print(f"\n🎭 Actor weight shapes:")
                for k in actor_weight_keys[:5]:
                    shape = list(state_dict[k].shape)
                    print(f"   - {k}: {shape}")

                    # Infer input/output from first linear layer
                    if 'mlp.0.weight' in k or 'net.0.weight' in k or ' trunk.0.weight' in k:
                        print(f"     → inferred input_dim: {shape[1]}")
                    if 'mlp.-1.weight' in k or 'net.-1.weight' in k or 'trunk.-1.weight' in k or 'output_layer.weight' in k:
                        print(f"     → inferred output_dim: {shape[0]}")

            elif net_weight_keys:
                print(f"\n🎭 Network weight shapes:")
                for k in net_weight_keys[:5]:
                    shape = list(state_dict[k].shape)
                    print(f"   - {k}: {shape}")

    print(f"\n{'='*60}")


def main():
    parser = argparse.ArgumentParser(description='Check PyTorch model input/output dimensions')
    parser.add_argument('--pt_path', type=str, required=True,
                        help='Path to the .pt/.pth file')
    args = parser.parse_args()

    pt_path = Path(args.pt_path)

    if not pt_path.exists():
        print(f"❌ File not found: {pt_path}")
        return

    check_pt_model(pt_path)


if __name__ == '__main__':
    main()
