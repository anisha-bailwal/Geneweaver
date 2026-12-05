
import subprocess


def get_gpu_info():
    try:
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "Get-CimInstance Win32_VideoController | "
                "Select-Object -ExpandProperty Name"
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode != 0:
            return {
                "available": False,
                "name": "Unknown",
                "status": "GPU detection failed"
            }

        gpu_name = result.stdout.strip().splitlines()

        if not gpu_name:
            return {
                "available": False,
                "name": "Unknown",
                "status": "No GPU detected"
            }

        return {
            "available": True,
            "name": ", ".join(gpu_name),
            "status": "Detected; compute support not verified"
        }

    except (subprocess.SubprocessError, OSError):
        return {
            "available": False,
            "name": "Unknown",
            "status": "GPU detection unavailable"
        }


if __name__ == "__main__":
    info = get_gpu_info()

    print("GENEWEAVER GPU MONITOR")
    print("=" * 35)
    print(f"GPU: {info['name']}")
    print(f"Detected: {info['available']}")
    print(f"Status: {info['status']}")

