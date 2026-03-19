import psutil

cpu = psutil.cpu_percent()
memory = psutil.virtual_memory()
disk = psutil.disk_usage('/')

print(f"1) Загрузка CPU: {cpu}%")
print(f"2) Использовано RAM: {memory.percent}%")
print(f"3) Загруженность диска: {disk.percent}%")