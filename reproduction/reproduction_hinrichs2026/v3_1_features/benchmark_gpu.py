"""GPU benchmark: WSN CPU vs GPU speedup on RTX 5060."""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import torch
from kymatio import Scattering1D


def main():
    J, Q = 8, 8
    shape = 2**15  # 32768 samples (~2s @ 16kHz)

    x = torch.from_numpy(np.random.randn(shape).astype("float32"))

    # CPU
    scattering_cpu = Scattering1D(J=J, Q=Q, shape=shape)
    t0 = time.time()
    out_cpu = scattering_cpu(x)
    t_cpu = time.time() - t0
    print(f"CPU:  {t_cpu * 1000:.1f}ms output_shape={tuple(out_cpu.shape)}")

    # GPU
    if torch.cuda.is_available():
        device = torch.device("cuda")
        print(f"GPU:  {torch.cuda.get_device_name(0)}")
        scattering_gpu = Scattering1D(J=J, Q=Q, shape=shape).to(device)

        # warmup
        for _ in range(3):
            _ = scattering_gpu(x.to(device))
        torch.cuda.synchronize()

        t0 = time.time()
        for _ in range(10):
            out_gpu = scattering_gpu(x.to(device))
        torch.cuda.synchronize()
        t_gpu = (time.time() - t0) / 10
        print(f"GPU:  {t_gpu * 1000:.1f}ms output_shape={tuple(out_gpu.shape)}")
        print(f"speedup: {t_cpu / t_gpu:.1f}x")
        # memory
        print(f"GPU mem: {torch.cuda.max_memory_allocated() / 1e6:.1f}MB")
    else:
        print("GPU:  not available")


if __name__ == "__main__":
    main()