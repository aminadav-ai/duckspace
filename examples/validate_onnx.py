#!/usr/bin/env python3
"""
Validate a MicroDuck .ONNX locomotion, trick, or recurrent LSTM policy for
compatibility with the DuckSpace.org 3D Physics Lab (MuJoCo WASM 50 Hz).

Supports both:
  1. Standard feed-forward MLP: obs [1, 61] -> actions [1, 14]
  2. Recurrent LSTM: obs [1, 61] + h_in [L, 1, H] + c_in [L, 1, H] -> actions [1, 14] + h_out + c_out

Usage:
    python3 examples/validate_onnx.py policies/BEST_alpha_walking.onnx
    python3 examples/validate_onnx.py policies/hannes-basketball-lstm.onnx
"""

import sys
import numpy as np

try:
    import onnxruntime as ort
except ImportError:
    print("Please install onnxruntime first: pip install onnxruntime numpy")
    sys.exit(1)

EXPECTED_OBS_LEN = 61
EXPECTED_ACT_LEN = 14


def validate_onnx(path: str) -> None:
    print(f"Checking ONNX policy: {path}")
    sess = ort.InferenceSession(path, providers=["CPUExecutionProvider"])
    inputs = sess.get_inputs()
    outputs = sess.get_outputs()

    if len(inputs) == 1 and len(outputs) == 1:
        in_name = inputs[0].name
        out_name = outputs[0].name
        test_obs = np.zeros((1, EXPECTED_OBS_LEN), dtype=np.float32)
        out = sess.run([out_name], {in_name: test_obs})[0]
        if out.shape != (1, EXPECTED_ACT_LEN):
            raise ValueError(f"Invalid output shape {out.shape}, expected (1, {EXPECTED_ACT_LEN})")
        print("OK! Valid feed-forward MLP DuckSpace.org policy:")
        print(f"  Input : {in_name} -> shape (1, {EXPECTED_OBS_LEN}) float32")
        print(f"  Output: {out_name} -> shape {out.shape} float32")
    elif len(inputs) == 3 and len(outputs) >= 3:
        obs_in = next((i for i in inputs if len(i.shape) == 2 and i.shape[1] == EXPECTED_OBS_LEN), inputs[0])
        state_ins = [i for i in inputs if i.name != obs_in.name]
        layers = int(state_ins[0].shape[0] or 1)
        hidden = int(state_ins[0].shape[2] or 256)
        feed = {
            obs_in.name: np.zeros((1, EXPECTED_OBS_LEN), dtype=np.float32),
            state_ins[0].name: np.zeros((layers, 1, hidden), dtype=np.float32),
            state_ins[1].name: np.zeros((layers, 1, hidden), dtype=np.float32),
        }
        res = sess.run(None, feed)
        act = next((r for r in res if r.shape == (1, EXPECTED_ACT_LEN)), None)
        if act is None:
            raise ValueError(f"No (1, {EXPECTED_ACT_LEN}) action tensor in outputs {[r.shape for r in res]}")
        print("OK! Valid recurrent LSTM DuckSpace.org policy:")
        print(f"  Input : {obs_in.name} (1, {EXPECTED_OBS_LEN}) + LSTM state ({layers}, 1, {hidden}) float32")
        print(f"  Output: actions (1, {EXPECTED_ACT_LEN}) + recurrent state float32")
    else:
        raise ValueError(
            f"Unsupported signature: {len(inputs)} inputs / {len(outputs)} outputs "
            f"(expected 1->1 MLP or 3->3 recurrent LSTM)"
        )

    print("Ready to upload or launch in 1 click at https://duckspace.org")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 examples/validate_onnx.py <path-to-policy.onnx>")
        sys.exit(1)
    validate_onnx(sys.argv[1])
