#!/usr/bin/env python3
"""Check ONNX model input/output dimensions.

Usage:
    python onnx_dim.py --onnx_path /path/to/your_model.onnx
"""

import argparse
import onnx
from pathlib import Path


def get_shape_string(shape):
    """Convert ONNX shape to readable string."""
    dims = []
    for dim in shape.dim:
        if dim.dim_value:
            dims.append(str(dim.dim_value))
        elif dim.dim_param:
            dims.append(f"${dim.dim_param}")
        else:
            dims.append("?")
    return f"[{', '.join(dims)}]"


def check_onnx_model(onnx_path):
    """Check ONNX model input/output dimensions."""
    print(f"\n{'='*60}")
    print(f"Checking ONNX model: {onnx_path}")
    print(f"{'='*60}\n")

    try:
        model = onnx.load(onnx_path)
    except Exception as e:
        print(f"❌ Failed to load model: {e}")
        return

    # Print model info
    print(f"📦 ONNX Version: {model.ir_version}")
    print(f"📦 Producer: {model.producer_name if model.producer_name else 'Unknown'}")
    print(f"📦 Graph: {model.graph.name}\n")

    # Input shapes
    print(f"📥 Inputs ({len(model.graph.input)}):")
    print("-" * 60)
    for i, input_tensor in enumerate(model.graph.input):
        name = input_tensor.name
        shape_str = get_shape_string(input_tensor.type.tensor_type.shape)
        elem_type = input_tensor.type.tensor_type.elem_type
        print(f"   [{i}] {name}")
        print(f"       Shape: {shape_str}")
        print(f"       Type: {elem_type} ({onnx.TensorProto.DataType.Name(elem_type)})")

        # Calculate total dimensions
        dims = [d.dim_value if d.dim_value else 1 for d in input_tensor.type.tensor_type.shape.dim]
        total = 1
        for d in dims:
            total *= d
        print(f"       Total dims: {total:,}")
        print()

    # Output shapes
    print(f"📤 Outputs ({len(model.graph.output)}):")
    print("-" * 60)
    for i, output_tensor in enumerate(model.graph.output):
        name = output_tensor.name
        shape_str = get_shape_string(output_tensor.type.tensor_type.shape)
        elem_type = output_tensor.type.tensor_type.elem_type
        print(f"   [{i}] {name}")
        print(f"       Shape: {shape_str}")
        print(f"       Type: {elem_type} ({onnx.TensorProto.DataType.Name(elem_type)})")

        # Calculate total dimensions
        dims = [d.dim_value if d.dim_value else 1 for d in output_tensor.type.tensor_type.shape.dim]
        total = 1
        for d in dims:
            total *= d
        print(f"       Total dims: {total:,}")
        print()

    # Summary
    print(f"{'='*60}")
    print(f"📊 Summary:")
    print(f"   Input shape:  {get_shape_string(model.graph.input[0].type.tensor_type.shape)}")
    print(f"   Output shape: {get_shape_string(model.graph.output[0].type.tensor_type.shape)}")

    # Calculate expected observation size
    input_shape = model.graph.input[0].type.tensor_type.shape
    if len(input_shape.dim) >= 2:
        batch_size = input_shape.dim[0].dim_value
        obs_dim = input_shape.dim[1].dim_value
        print(f"   → batch_size: {batch_size}")
        print(f"   → obs_dim: {obs_dim}")

        # Try to infer history_length
        output_shape = model.graph.output[0].type.tensor_type.shape
        action_dim = output_shape.dim[1].dim_value if len(output_shape.dim) >= 2 else None

        if action_dim:
            print(f"   → action_dim: {action_dim}")

            # Common single observation sizes
            single_obs_options = {
                48: "24 (base) × 2 (LR)",
                87: "87 (6 terms + 26 joints)",
                93: "31 (base) × 3 (LR) or 93 terms",
            }
            if obs_dim in single_obs_options:
                print(f"   → Single obs: {single_obs_options[obs_dim]}")

            # Try to guess history_length
            if obs_dim == 87 or obs_dim == 93:
                possible_history = [obs_dim // 87, obs_dim // 93, obs_dim // 48]
                for h in possible_history:
                    if h > 0:
                        print(f"   → Possible history_length: {h}")

    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(description='Check ONNX model input/output dimensions')
    parser.add_argument('--onnx_path', type=str, required=True,
                        help='Path to the .onnx file')
    args = parser.parse_args()

    onnx_path = Path(args.onnx_path)

    if not onnx_path.exists():
        print(f"❌ File not found: {onnx_path}")
        return

    check_onnx_model(onnx_path)


if __name__ == '__main__':
    main()
