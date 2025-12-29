import sys, subprocess
import torch

def run(cmd: str) -> str:
    try:
        out = subprocess.check_output(["bash", "-lc", cmd], stderr=subprocess.STDOUT).decode()
        return out.strip()
    except Exception as e:
        return f"ERR: {e}"

print("Python:", sys.version)
print("Torch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("CUDA version (torch):", torch.version.cuda)
print("GPU:", run("nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader"))
