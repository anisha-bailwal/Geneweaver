
import psutil


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_memory_usage():
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "percentage": memory.percent
    }


def get_system_report():
    return {
        "cpu_usage": get_cpu_usage(),
        "memory": get_memory_usage()
    }


if __name__ == "__main__":
    report = get_system_report()

    print("=" * 40)
    print("GENEWEAVER PERFORMANCE MONITOR")
    print("=" * 40)

    print(f"CPU Usage: {report['cpu_usage']}%")

    memory = report["memory"]

    print(f"Total RAM: {memory['total_gb']} GB")
    print(f"Used RAM: {memory['used_gb']} GB")
    print(f"Available RAM: {memory['available_gb']} GB")
    print(f"Memory Usage: {memory['percentage']}%")
