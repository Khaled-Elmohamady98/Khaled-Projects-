import psutil
import platform
import socket
import uuid
from datetime import datetime   # note 

# -----------------------------
# SYSTEM INFORMATION
# -----------------------------
def get_system_info():
    print("===== SYSTEM INFORMATION =====")
    print("System:", platform.system())
    print("Node Name:", platform.node())
    print("Release:", platform.release())
    print("Version:", platform.version())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor())
    print()

# -----------------------------
# CPU INFORMATION
# -----------------------------
def get_cpu_info():
    print("===== CPU INFORMATION =====")
    print("Physical cores:", psutil.cpu_count(logical=False))
    print("Total cores:", psutil.cpu_count(logical=True))
    print("CPU Usage:", psutil.cpu_percent(interval=1), "%")
    
    freq = psutil.cpu_freq()
    if freq:
        print("Max Frequency:", round(freq.max,2), "Mhz")
        print("Current Frequency:", round(freq.current,2), "Mhz")
    print()


# -----------------------------
# MEMORY INFORMATION
# -----------------------------
def get_memory_info():
    print("===== MEMORY INFORMATION =====")
    
    memory = psutil.virtual_memory()
    
    print("Total RAM:", round(memory.total / (1024**3),2), "GB")
    print("Available RAM:", round(memory.available / (1024**3),2), "GB")
    print("Used RAM:", round(memory.used / (1024**3),2), "GB")
    print("RAM Usage:", memory.percent, "%")
    print()


# -----------------------------
# DISK INFORMATION
# -----------------------------
def get_disk_info():
    print("===== DISK INFORMATION =====")
    
    partitions = psutil.disk_partitions()
    
    for partition in partitions:
        print("Partition:", partition.device)
        
        try:
            usage = psutil.disk_usage(partition.mountpoint)
        except PermissionError:
            continue
        
        print("  Total Size:", round(usage.total / (1024**3),2), "GB")
        print("  Used:", round(usage.used / (1024**3),2), "GB")
        print("  Free:", round(usage.free / (1024**3),2), "GB")
        print("  Usage:", usage.percent, "%")
    
    print()


# -----------------------------
# NETWORK INFORMATION
# -----------------------------
def get_network_info():
    print("===== NETWORK INFORMATION =====")
    
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
    
    print("Hostname:", hostname)
    print("IP Address:", ip_address)
    
    mac = ':'.join(['{:02x}'.format((uuid.getnode() >> elements) & 0xff) 
                    for elements in range(0,8*6,8)][::-1]) # note
    
    print("MAC Address:", mac)
    
    net_io = psutil.net_io_counters()
    
    print("Bytes Sent:", round(net_io.bytes_sent / (1024**2),2), "MB")
    print("Bytes Received:", round(net_io.bytes_recv / (1024**2),2), "MB")
    
    print()


# -----------------------------
# BATTERY INFORMATION
# -----------------------------
def get_battery_info():
    print("===== BATTERY INFORMATION =====")
    
    battery = psutil.sensors_battery()
    
    if battery:
        print("Battery Percentage:", battery.percent, "%")
        print("Plugged In:", battery.power_plugged)
    else:
        print("Battery information not available.")
    
    print()


# -----------------------------
# SYSTEM UPTIME
# -----------------------------
def get_uptime():
    print("===== SYSTEM UPTIME =====")
    
    #boot_time = psutil.boot_time()
    boot_time = datetime.fromtimestamp(psutil.boot_time()) #note
    
    now = datetime.now()
    uptime = now - boot_time
    
    print("Boot Time:", boot_time)
    print("Uptime:", uptime)
    
    print()


# -----------------------------
# MAIN FUNCTION
# -----------------------------
def main():
    
    print("\n==============================")
    print("   SYSTEM HEALTH REPORT")
    print("==============================\n")
    
    get_system_info()
    get_cpu_info()
    get_memory_info()
    get_disk_info()
    get_network_info()
    get_battery_info()
    get_uptime()


if __name__ == "__main__":
    main()