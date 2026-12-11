import psutil
import platform
import os
import requests
import json

#1.定义告警阀值（为了测试，可以把CPU阈值设为1，这样一跑就会告警）
THRESHOLDS = {
    "cpu": 1.0,
    "memory": 85.0,
    "disk": 90.0
}

# 你的钉钉 Webhook 地址（记得替换成你自己的）
WEBHOOK_URL = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=952112ee-7720-4083-a1b8-0a30b2b58ff7"

def send_wecom_alert(message):
    """发送企业微信告警"""
    # 如果没填 Webhook 地址，就只在终端打印
    if "你的Key填在这里" in WEBHOOK_URL:
        print(f"[模拟告警] 准备发送消息: {message}")
        return

    headers = {'Content-Type': 'application/json'}
    data = {
        "msgtype": "text",
        "text": {
            "content": f"【服务器告警】\n{message}"
        }
    }
    
    try:
        response = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(data))
        # 企业微信返回的结果是一个 JSON，如果 errcode 为 0 就是成功
        result = response.json()
        if result.get("errcode") == 0:
            print("✅ 告警消息已成功发送到企业微信！")
        else:
            print(f"❌ 告警发送失败: {result}")
    except Exception as e:
        print(f"❌ 发送告警时发生错误: {e}")

def get_cpu_info():
    cpu_percent = psutil.cpu_percent(interval=1)
    return cpu_percent, f"CPU 使用率: {cpu_percent}%"

def get_memory_info():
    mem = psutil.virtual_memory()
    total = round(mem.total / (1024**3), 2)
    used = round(mem.used / (1024**3), 2)
    return mem.percent, f"内存使用率: {mem.percent}% (已用 {used}GB / 总计 {total}GB)"

def get_disk_info():
    disk = psutil.disk_usage('/')
    total = round(disk.total / (1024**3), 2)
    used = round(disk.used / (1024**3), 2)
    return disk.percent, f"磁盘 / 使用率: {disk.percent}% (已用 {used}GB / 总计 {total}GB)"

def main():
    print("=" * 30)
    print("   Linux 自动化巡检报告")
    print("=" * 30)
    
    hostname = platform.node()
    os_info = f"{platform.system()} {platform.release()}"
    print(f"主机名: {hostname}")
    print(f"操作系统: {os_info}")
    print("-" * 30)

    # 收集告警信息列表
    alerts = []

    # 获取各项指标
    cpu_p, cpu_msg = get_cpu_info()
    mem_p, mem_msg = get_memory_info()
    disk_p, disk_msg = get_disk_info()

    print(cpu_msg)
    print(mem_msg)
    print(disk_msg)

    # 2. 判断是否触发阈值
    if cpu_p > THRESHOLDS["cpu"]:
        alerts.append(cpu_msg)
    if mem_p > THRESHOLDS["memory"]:
        alerts.append(mem_msg)
    if disk_p > THRESHOLDS["disk"]:
        alerts.append(disk_msg)

    # 3. 如果有告警，组装信息并发送
    if alerts:
        print("-" * 30)
        print("⚠️ 发现异常指标，准备发送告警...")
        
        # 把主机名和异常信息拼在一起
        alert_content = f"主机: {hostname}\n系统: {os_info}\n异常指标:\n"
        for alert in alerts:
            alert_content += f"- {alert}\n"
            
        send_wecom_alert(alert_content)
    else:
        print("-" * 30)
        print("✅ 所有指标正常，无需告警。")

    print("=" * 30)

if __name__ == "__main__":
    main()
    