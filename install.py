"""
Install script for ComfyDeploy / ComfyUI custom-node installers.
This is the same CUDA12-pinned dependency install performed by __init__.py.
"""

import subprocess
import sys


def run(cmd):
    print("[insightface-runtime-deps-gpu-cuda12-v5 install.py] running:", " ".join(cmd), flush=True)
    subprocess.check_call(cmd)


run([sys.executable, "-m", "pip", "uninstall", "-y", "onnxruntime", "onnxruntime-gpu"])
run([
    sys.executable,
    "-m",
    "pip",
    "install",
    "--no-cache-dir",
    "--force-reinstall",
    "Cython",
    "numpy<2.3",
    "opencv-python-headless",
    "insightface==0.7.3",
    "onnxruntime-gpu==1.20.1",
])
