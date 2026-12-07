import platform
import os
import psutil

def get_system_info():
    return {
        "OS": platform.system(),
        "OS version": platform.freedesktop_os_release()["PRETTY_NAME"],
        "Hostname": platform.node(),
        "Python version": platform.python_version()
    }

def get_cpu_info():
    return {
        "CPU Model": platform.processor(),
        "Total CPU Count": psutil.cpu_count(),
        "Physical CPU Count": psutil.cpu_count(logical=False),
        "CPU Usage (%)": str(psutil.cpu_percent(interval=1)) + "%",
        "CPU Frequency (MHz)": str(psutil.cpu_freq().current) + " MHz",
    }

def get_memory_info():
    mem_data = psutil.virtual_memory()
    return {
        "Total": format(mem_data.total / 1000**3, ".2f") + " GB",
        "Available": format(mem_data.available / 1000**3, ".2f") + " GB",
        "Percent": str(mem_data.percent) + "%",
        "Used": format(mem_data.used / 1000**3, ".2f") + " GB",
        "Free": format(mem_data.free / 1000**3, ".2f") + " GB"
    }

def get_disk_info():
    disk_data = psutil.disk_usage('/')
    return {
        "Total": format(disk_data.total / 1000**3, ".2f") + " GB",
        "Used": format(disk_data.used / 1000**3, ".2f") + " GB",
        "Free": format(disk_data.free / 1000**3, ".2f") + " GB",
        "Percent": str(disk_data.percent) + "%"
    }


def print_data(system, info_dict):
    print(f'\n########## {system} ##########')
    for key, value in info_dict.items():
        print(f'- {key}: {value}')
    print('#########################')


def main():
    sys_info = get_system_info()
    cpu_info = get_cpu_info()
    mem_info = get_memory_info()
    disk_info = get_disk_info()

    print_data("System", sys_info)
    print_data("CPU", cpu_info)
    print_data("Memory", mem_info)
    print_data("Disk", disk_info)


if __name__ == "__main__":
    main()
    