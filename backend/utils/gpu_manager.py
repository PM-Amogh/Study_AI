import subprocess

def check_gpu_available() -> bool:
    try:
        result = subprocess.run(["nvidia-smi"], capture_output=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def get_gpu_info() -> dict:
    if not check_gpu_available():
        return {"available": False}
    return {"available": True}