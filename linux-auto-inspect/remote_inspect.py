import paramiko
import configparser
import os
import sys
import json
import requests

def load_config():
    config = configparser.ConfigParser()
    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, 'config.ini')
    
    if not os.path.exists(config_path):
        print("❌ 找不到 config.ini，请复制 config.ini.example 并重命名为 config.ini 填写真实信息。")
        sys.exit(1)
        
    config.read(config_path, encoding='utf-8')
    hosts = {}
    # 解析所有配置的主机
    if 'target_hosts' in config:
        for key, value in config['target_hosts'].items():
            if not key.startswith('#'): # 过滤掉注释行
                ip, user, pwd = value.split(',')
                hosts[ip] = {"user": user, "pwd": pwd}
                
    webhook_url = config.get('wecom', 'webhook_url')
    return hosts, webhook_url

def send_wecom_alert(webhook_url, message):
    if "你的Key填在这里" in webhook_url:
        print(f"[模拟告警] 准备发送消息: {message}")
        return
    headers = {'Content-Type': 'application/json'}
    data = {"msgtype": "text", "text": {"content": f"【多机巡检告警】\n{message}"}}
    try:
        requests.post(webhook_url, headers=headers, data=json.dumps(data))
        print("✅ 告警消息已发送！")
    except Exception as e:
        print(f"❌ 发送告警失败: {e}")

def remote_inspect(ip, user, pwd):
    """通过 SSH 连接远程服务器并获取指标"""
    print(f"正在连接主机: {ip} ...")
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy()) # 自动接受未知主机指纹
    
    try:
        # 尝试连接（设置 3 秒超时）
        ssh.connect(hostname=ip, username=user, password=pwd, timeout=3)
        
        # 执行 Linux 命令，获取 CPU 和 内存 使用率
        # top -bn1 获取一次 CPU 信息；free -m 获取内存
        cmd = "top -bn1 | grep 'Cpu(s)' | sed 's/.*, *\\([0-9.]*\\)%* id.*/\\1/' | awk '{print 100 - $1}'; free -m | awk 'NR==2{printf \"%.2f\", $3*100/$2 }'"
        
        stdin, stdout, stderr = ssh.exec_command(cmd)
        result = stdout.read().decode().strip().split('\n')
        
        if len(result) >= 2:
            cpu_usage = float(result[0])
            mem_usage = float(result[1])
            
            # 判断是否超过阈值（这里为了演示，写死80）
            if cpu_usage > 80 or mem_usage > 80:
                return f"主机: {ip}\n- CPU: {cpu_usage}%\n- 内存: {mem_usage}%\n状态: ⚠️ 异常"
            else:
                return f"主机: {ip}\n- CPU: {cpu_usage}%\n- 内存: {mem_usage}%\n状态: ✅ 正常"
        else:
            return f"主机: {ip}\n- 获取数据失败，命令输出异常。"
            
    except Exception as e:
        return f"主机: {ip}\n- ❌ 连接失败: {e}"
    finally:
        ssh.close()

def main():
    hosts, webhook_url = load_config()
    if not hosts:
        print("⚠️ 未配置任何巡检目标。")
        return

    print(f"开始批量巡检，共 {len(hosts)} 台主机...")
    alert_messages = []
    
    for ip, auth in hosts.items():
        result = remote_inspect(ip, auth["user"], auth["pwd"])
        print(result)
        print("-" * 20)
        
        if "异常" in result or "失败" in result:
            alert_messages.append(result)
            
    # 如果存在异常或连接失败，触发告警
    if alert_messages:
        final_alert = "\n\n".join(alert_messages)
        send_wecom_alert(webhook_url, final_alert)

if __name__ == "__main__":
    main()