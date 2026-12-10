import psutil
import platform
import os

def get_cpu_info():
    cpu_percent = psutil.cpu_percent(interval=1)
    return f"CPU 使用率：{cpu_percent}%"

def get_memory_info():
    mem = psutil.virtual_memory()
    #把字节换算成GB，保留两位小数
    total = round(mem.total / (1024**3), 2)
    used = round(mem.used / (1024**3), 2)
    return f"内存使用率：{mem.percent}%(已用 {used}GB / 总计 {total}GB)"
def get_disk_info():
    #获取根目录 / 的磁盘情况
    disk = psutil.disk_usage('/')
    total = round(disk.total / (1024**3),2)
    used = round(disk.used / (1024**3),2)
    return f"磁盘 / 使用率:{disk.percent}% (已用 {used}GB / 总计 {total}GB)"
def main():
    print("=" * 30)
    print(" Linux 自动化巡检报告")
    print("=" * 30)
    print(f"主机名: {platform.node()}")
    print(f"操作系统: {platform.system()} {platform.release()}")
    print("-" * 30)
    print(get_cpu_info())
    print(get_memory_info())
    print(get_disk_info())
    print("=" * 30)

if __name__ == "__main__":
    main()