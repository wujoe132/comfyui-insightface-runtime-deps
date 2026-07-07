"""
ComfyUI dependency-only custom node for IPAdapter FaceID on CUDA 12.

Purpose:
- Ensure insightface is installed.
- Remove incompatible onnxruntime / onnxruntime-gpu versions that may look for CUDA 13.
- Install a CUDA 12-compatible onnxruntime-gpu pin.
- Export no actual ComfyUI nodes.

This repo is meant for ComfyDeploy custom node installation.
"""

import importlib.util
import os
import subprocess
import sys


NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}


def _run(cmd):
    print("[insightface-runtime-deps-gpu-cuda12-v5] running:", " ".join(cmd), flush=True)
    subprocess.check_call(cmd)


def _ensure_runtime():
    desired_ort = "1.20.1"

    try:
        import onnxruntime as ort
        providers = ort.get_available_providers()
        version = getattr(ort, "__version__", "unknown")
        print(
            f"[insightface-runtime-deps-gpu-cuda12-v5] existing onnxruntime {version}, providers={providers}",
            flush=True,
        )

        if version != desired_ort or "CUDAExecutionProvider" not in providers:
            raise RuntimeError(
                f"Need onnxruntime-gpu=={desired_ort} with CUDAExecutionProvider, got {version} {providers}"
            )
    except Exception as exc:
        print(
            "[insightface-runtime-deps-gpu-cuda12-v5] reinstalling CUDA12 ORT stack because:",
            repr(exc),
            flush=True,
        )
        _run([sys.executable, "-m", "pip", "uninstall", "-y", "onnxruntime", "onnxruntime-gpu"])
        _run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "--force-reinstall",
            "numpy<2.3",
            "opencv-python-headless",
            "onnxruntime-gpu==1.20.1",
        ])

    if importlib.util.find_spec("insightface") is None:
        _run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "--no-cache-dir",
            "Cython",
            "insightface==0.7.3",
        ])

    try:
        import onnxruntime as ort
        import insightface
        print(
            f"[insightface-runtime-deps-gpu-cuda12-v5] OK: onnxruntime={ort.__version__}, providers={ort.get_available_providers()}",
            flush=True,
        )
        print(
            f"[insightface-runtime-deps-gpu-cuda12-v5] OK: insightface={getattr(insightface, '__version__', 'unknown')}",
            flush=True,
        )
    except Exception as exc:
        print(
            "[insightface-runtime-deps-gpu-cuda12-v5] verification failed:",
            repr(exc),
            flush=True,
        )
        raise


# Run at ComfyUI startup. This is dependency-only; no nodes are exported.
try:
    _ensure_runtime()
except Exception as exc:
    print("[insightface-runtime-deps-gpu-cuda12-v5] startup install failed:", repr(exc), flush=True)
    # Raise so the failure is visible in logs instead of silently continuing to a later FaceID crash.
    raise
