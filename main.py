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
        "CPU Count": psutil.cpu_count(),
        "CPU Usage (%)": psutil.cpu_percent(),
        "CPU Frequency (MHz)": psutil.cpu_freq()[0],
    }

def get_memory_info():
    mem_data = psutil.virtual_memory()
    return {
        "Total": mem_data[0],
        "Available": mem_data[1],
        "Percent": mem_data[2],
        "Used": mem_data[3],
        "Free": mem_data[4]
    }

def get_disk_info():
    disk_data = psutil.disk_usage('/')
    return {
        "Total": disk_data[0],
        "Used": disk_data[1],
        "Free": disk_data[2],
        "Percent": disk_data[3]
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
