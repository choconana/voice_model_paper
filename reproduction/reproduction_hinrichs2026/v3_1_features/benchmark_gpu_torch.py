"""GPU benchmark using ScatteringTorch1D (kymatio PyTorch backend)."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import torch


def main():
    # Try kymatio.torch (PyTorch backend with CUDA support)
    try:
        from kymatio.torch import Scattering1D as ScatteringTorch1D
    except ImportError:
        print("kymatio.torch not available")
        return

    J, Q = 8, 8
    shape = 2**15

    x_cpu = torch.from_numpy(np.random.randn(shape).astype("float32"))

    # CPU (torch backend on CPU)
    scattering_cpu = ScatteringTorch1D(J=J, Q=Q, shape=shape)
    t0 = time.time()
    out_cpu = scattering_cpu(x_cpu)
    t_cpu = time.time() - t0
    print(f"CPU (torch):  {t_cpu * 1000:.1f}ms output_shape={tuple(out_cpu.shape)}")

    # GPU
    if torch.cuda.is_available():
        device = torch.device("cuda")
        print(f"GPU device:  {torch.cuda.get_device_name(0)}")
        scattering_gpu = ScatteringTorch1D(J=J, Q=Q, shape=shape).to(device)
        x_gpu = x_cpu.to(device)

        # warmup
        for _ in range(3):
            _ = scattering_gpu(x_gpu)
        torch.cuda.synchronize()

        t0 = time.time()
        for _ in range(10):
            out_gpu = scattering_gpu(x_gpu)
        torch.cuda.synchronize()
        t_gpu = (time.time() - t0) / 10
        print(f"GPU (torch):  {t_gpu * 1000:.1f}ms output_shape={tuple(out_gpu.shape)}")
        print(f"speedup: {t_cpu / t_gpu:.1f}x")
        print(f"GPU mem peak: {torch.cuda.max_memory_allocated() / 1e6:.1f}MB")


if __name__ == "__main__":
    main()