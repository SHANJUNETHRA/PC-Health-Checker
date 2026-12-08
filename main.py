
import platform
import psutil

print("\n===== PC HEALTH CHECKER =====")

print("Computer:", platform.node())
print("Windows:", platform.platform())
print("Architecture:", platform.machine())

print("\nCPU Usage:", psutil.cpu_percent(interval=1), "%")

ram = psutil.virtual_memory()
print("RAM Usage:", ram.percent, "%")
print("RAM Available:", round(ram.available / (1024**3), 2), "GB")

disk = psutil.disk_usage("C:\\")
print("Disk Usage:", disk.percent, "%")
print("Free Disk Space:", round(disk.free / (1024**3), 2), "GB")

print("\n===== CHECK COMPLETED =====")
