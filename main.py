import platform
import psutil
import time  
import subprocess

REFRESH_INTERVAL = 2

def bytes_to_gb_str(val):
    return f"{format(val / 1000**3, '.2f')} GB"

## SYSTEM INFO
def get_system_info():
    return {
        "OS": platform.system(),
        "OS version": platform.freedesktop_os_release()["PRETTY_NAME"],
        "Hostname": platform.node(),
        "Python version": platform.python_version()
    }

## CPU INFO
def get_cpu_info():
    return {
        "cpu_model": platform.processor() if platform.processor != "" else "N/A", # An empty string is returned if the value cannot be determined.
        "logical_cpus": psutil.cpu_count(),
        "physical_cpus": psutil.cpu_count(logical=False),
        "cpu_usage": psutil.cpu_percent(),
        "cpu_freq": psutil.cpu_freq().current, # can cause errors if None
    }

def format_cpu_data(cpu_data):
    return {
        "CPU Model": cpu_data['cpu_model'],
        "Logical CPU Count": cpu_data['logical_cpus'],
        "Physical CPU Count": cpu_data['physical_cpus'],
        "CPU Usage": f"{cpu_data['cpu_usage']}%",
        "CPU Frequency": f"{cpu_data['cpu_freq']:.2f} MHz"
    }

## MEMORY INFO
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

## DISK INFO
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

## NETWORK INFO
def get_network_info(prev_network_data):
    network_data = psutil.net_io_counters()
    return {
        "bytes_sent": network_data.bytes_sent,
        "bytes_recv": network_data.bytes_recv,
        "download_bytes": 0 if prev_network_data['received'] is None else (network_data.bytes_recv - prev_network_data['received']) / REFRESH_INTERVAL,
        "upload_bytes": 0 if prev_network_data['received'] is None else (network_data.bytes_sent - prev_network_data['sent']) / REFRESH_INTERVAL
    }

def format_network_data(net_data):
    return {
        "Bytes Sent": f"{net_data['bytes_sent'] / 1000:.2f} KB",
        "Bytes Received": f"{net_data['bytes_recv'] / 1000:.2f} KB",
        "Download Speed": "Calculating..." if net_data['download_bytes'] == 0 else f"{net_data['download_bytes'] / 1000:.2f} KB/s",
        "Upload Speed": "Calculating..." if net_data['upload_bytes'] == 0 else f"{net_data['upload_bytes'] / 1000:.2f} KB/s"
    }

## PROC INFO
def get_processes_info():
    processes = []

    for proc in psutil.process_iter():
        try:
            proc.cpu_percent(interval=None)
            
            processes.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    time.sleep(1)

    proc_data = []
    for proc in processes:
        try:
            proc_data.append({
                'pid': proc.pid,
                'name': proc.name(),
                'cpu_usage': proc.cpu_percent(interval=None),
                'memory_usage': proc.memory_info().rss
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return sorted(proc_data, key=lambda x:x['cpu_usage'], reverse=True)

def format_processes_data(proc_data):
    proc_data = proc_data[:10]
    proc_info = []

    for proc in proc_data:
        proc_info.append({
            "PID": proc['pid'],
            "Name": proc['name'],
            "CPU Usage": f"{proc['cpu_usage']:.1f}%",
            "Memory Usage": f"{proc['memory_usage'] / 1024**2:.2f} MB"
        })

    return proc_info

# COLLECT, FORMAT AND DISPLAY DATA
def print_data(system, info_data):
    print(f'\n########## {system} ##########')
    if isinstance(info_data ,list):
        for info_dict in info_data:
            dict_str = ''
            for key, value in info_dict.items():
                dict_str += f'| {key}: {value} |'
            print(dict_str)
    else:
        for key, value in info_data.items():
            print(f'- {key}: {value}')

    print('#########################')

def print_data_dict(data_dict):
    
    for key, value in data_dict.items():
        print_data(key, value)

def collect_data(prev_network_data):
    return {
        "System": get_system_info(),
        "CPU": get_cpu_info(),
        "Memory": get_memory_info(),
        "Disk": get_disk_info(),
        "Network": get_network_info(prev_network_data),
        "Processes": get_processes_info()
    }

def format_data(data_dict):
    return {
        "System": data_dict['System'],
        "CPU": format_cpu_data(data_dict['CPU']),
        "Memory": format_memory_data(data_dict['Memory']),
        "Disk": format_disk_data(data_dict['Disk']),
        "Network": format_network_data(data_dict['Network']),
        "Processes": format_processes_data(data_dict['Processes'])
    }

def main():
    prev_network_data = {
        'sent': None,
        'received': None
    }
    try:
        while True:
            raw_data = collect_data(prev_network_data)
            formatted_data = format_data(raw_data)
            subprocess.run(['clear'])
            print_data_dict(formatted_data)

            prev_network_data['sent'] = raw_data['Network']['bytes_sent']
            prev_network_data['received'] = raw_data['Network']['bytes_recv']

            time.sleep(REFRESH_INTERVAL)
    except KeyboardInterrupt:
        print("\n Manually stopped monitoring")

if __name__ == "__main__":
    main()
