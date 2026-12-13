# Day04 - 多机批量巡检与SSH

## 1. 实验目标
使用 Python 的 `paramiko` 库，通过 SSH 协议远程连接腾讯云服务器，实现多机批量巡检，并将异常结果通过企业微信 Webhook 推送。

## 2. 实验步骤
1. **配置腾讯云服务器**：购买腾讯云服务器，在安全组放行 22 端口，并为 `ubuntu` 用户设置密码。
2. **修改本地配置**：在 `config.ini` 中配置目标主机的 IP、用户名和密码。
3. **编写核心代码**：引入 `paramiko`，编写 `remote_inspect.py`，实现 SSH 连接并执行 Linux 命令获取指标。
4. **处理敏感信息**：将真实的 `config.ini` 加入 `.gitignore`，并提供 `config.ini.example` 作为模板。

## 3. 运行结果
### 3.1 本地执行巡检脚本
在本地电脑终端执行 `python remote_inspect.py`，成功通过 SSH 连接腾讯云主机并获取指标：

<img src="images/day04-ssh-result.png" alt="本地执行巡检脚本" width="600">

### 3.2 腾讯云控制台状态
验证腾讯云服务器处于正常运行状态：

<img src="images/day04-tencent-console.png" alt="腾讯云控制台状态" width="600">

### 3.3 服务器内部 IP 验证
在云服务器内执行 `curl ifconfig.me`，验证公网 IP 与配置文件中一致：

<img src="images/day04-ip-check.png" alt="服务器内部IP验证" width="600">

```text
开始批量巡检，共 1 台主机...
正在连接主机: 119.29.6.118 ...
主机: 119.29.6.118
- CPU: 6.2%
- 内存: 12.99%
状态: ✅ 正常
--------------------
```