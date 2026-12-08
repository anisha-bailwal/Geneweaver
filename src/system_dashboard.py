
from src.performance_monitor import get_system_report
from src.gpu_monitor import get_gpu_info


def display_dashboard():
    system = get_system_report()
    gpu = get_gpu_info()

    print("\n" + "=" * 45)
    print("          GENEWEAVER SYSTEM DASHBOARD")
    print("=" * 45)

    print("\nCPU PERFORMANCE")
    print("-" * 45)
    print(f"CPU Usage: {system['cpu_usage']}%")

    print("\nMEMORY PERFORMANCE")
    print("-" * 45)

    memory = system["memory"]

    print(f"Total RAM: {memory['total_gb']} GB")
    print(f"Used RAM: {memory['used_gb']} GB")
    print(f"Available RAM: {memory['available_gb']} GB")
    print(f"Memory Usage: {memory['percentage']}%")

    print("\nGPU INFORMATION")
    print("-" * 45)
    print(f"GPU Name: {gpu['name']}")
    print(f"GPU Detected: {gpu['available']}")
    print(f"GPU Status: {gpu['status']}")

    print("\n" + "=" * 45)


if __name__ == "__main__":
    display_dashboard()
