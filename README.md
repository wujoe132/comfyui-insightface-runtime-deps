# comfyui-insightface-runtime-deps-gpu-cuda12-v5

Dependency-only ComfyUI custom node for IPAdapter FaceID on ComfyDeploy CUDA 12 containers.

It exports no nodes. It only installs:

- insightface==0.7.3
- onnxruntime-gpu==1.20.1
- numpy<2.3
- opencv-python-headless

Why this exists:

The latest `onnxruntime-gpu` may look for `libcudart.so.13` on some builds. This repo force-removes existing ORT packages and pins `onnxruntime-gpu==1.20.1`, which is intended for CUDA 12-era containers.

Expected log:

```text
[insightface-runtime-deps-gpu-cuda12-v5] OK: onnxruntime=1.20.1, providers=['TensorrtExecutionProvider', 'CUDAExecutionProvider', 'CPUExecutionProvider']
[insightface-runtime-deps-gpu-cuda12-v5] OK: insightface=0.7.3
```

If you still see `libcudart.so.13`, the old dependency repo/container cache is still being used or `onnxruntime-gpu` was upgraded after this repo ran.
