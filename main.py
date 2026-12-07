import platform
import psutil    

def bytes_to_gb_str(val):
    return f'{format(val / 1000**3, '.2f')} GB'

def get_system_info():
    return {
        "OS": platform.system(),
        "OS version": platform.freedesktop_os_release()["PRETTY_NAME"],
        "Hostname": platform.node(),
        "Python version": platform.python_version()
    }

def get_cpu_info():
    return {
        "cpu_model": platform.processor(),
        "logical_cpus": psutil.cpu_count(),
        "physical_cpus": psutil.cpu_count(logical=False),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "cpu_freq": psutil.cpu_freq().current,
    }

def format_cpu_data(cpu_data):
    return {
        "CPU Model": cpu_data['cpu_model'],
        "Logical CPU Count": cpu_data['logical_cpus'],
        "Physical CPU Count": cpu_data['physical_cpus'],
        "CPU Usage": f"{cpu_data['cpu_usage']}%",
        "CPU Frequency": f"{cpu_data['cpu_freq']} MHz"
    }

def get_memory_info():
    mem_data = psutil.virtual_memory()
    return {
        "total": mem_data.total,
        "available": mem_data.available,
        "percent": mem_data.percent,
        "used": mem_data.used,
        "free": mem_data.free
    }

def format_memory_data(mem_data):
    return {
        "Total": bytes_to_gb_str(mem_data['total']),
        "Available": bytes_to_gb_str(mem_data['available']),
        "Percent": f"{mem_data['percent']}%",
        "Used": bytes_to_gb_str(mem_data['used']),
        "Free": bytes_to_gb_str(mem_data['free'])
    }

def get_disk_info():
    disk_data = psutil.disk_usage('/')
    return {
        "total": disk_data.total,
        "used": disk_data.used,
        "free": disk_data.free,
        "percent": disk_data.percent
    }

def format_disk_data(disk_data):
    return {
        "Total": bytes_to_gb_str(disk_data['total']),
        "Used": bytes_to_gb_str(disk_data['used']),
        "Free": bytes_to_gb_str(disk_data['free']),
        "Percent": f"{disk_data['percent']}%"
    }

def get_network_info():
    network_data = psutil.net_io_counters()
    return {
        "bytes_sent": network_data.bytes_sent,
        "bytes_recv": network_data.bytes_recv,

    }

def format_network_data(net_data):
    return {
        "Bytes Sent": f"{net_data['bytes_sent']} bytes",
        "Bytes Received": f"{net_data['bytes_recv']} bytes"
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
    net_info = get_network_info()

    print_data("System", sys_info)
    print_data("CPU", format_cpu_data(cpu_info))
    print_data("Memory", format_memory_data(mem_info))
    print_data("Disk", format_disk_data(disk_info))
    print_data("Network", format_network_data(net_info))


if __name__ == "__main__":
    main()
    