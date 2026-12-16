# Linux 生产级自动化巡检与告警工具

本项目基于 Python 和 Shell 开发，用于自动化采集 Linux 服务器的 CPU、内存、磁盘等指标，并支持企业微信 Webhook 告警。

## 🛠 技术栈
- Python 3
- psutil (系统指标采集)
- requests (Webhook 告警请求)
- configparser (配置文件解析)
- Shell (自动化启动脚本)
- Docker（容器化打包与运行）
- Docker Compose
- Kubernetes / K3s（Deployment / Service / ConfigMap / Secret）

## 📈 当前进度
- [x] 项目初始化
- [x] 编写基础指标采集脚本 (Day01)
- [x] 增加阈值判断与 Webhook 告警 (Day02)
- [x] 抽离配置文件与 Shell 封装 (Day03)
- [x] 增加多机批量巡检功能 (Day04)
- [x] Docker 容器化初探与镜像构建 (Day05)
- [x] Docker Compose 多容器编排 (Day06)
- [x] K3s 轻量 Kubernetes 集群与核心对象实践 (Day07)

## 📖 实验记录
- [Day01 - 基础巡检脚本指标采集](docs/Day01_巡检脚本基础指标采集.md)
- [Day02 - 巡检脚本告警功能](docs/Day02_巡检脚本告警功能.md)
- [Day03 - 配置文件抽离与 Shell 封装](docs/Day03_配置文件与Shell封装.md)
- [Day04 - 多机批量巡检与SSH](docs/Day04_多机批量巡检与SSH.md)
- [Day05 - Docker 容器化初探](docs/Day05_Docker容器化初探.md)
- [Day06 - Docker Compose 多容器编排](docs/Day06_Docker_Compose多容器编排.md)
- [Day07 - K3s轻量Kubernetes集群与核心对象实践](docs/Day07_K3s轻量Kubernetes集群与核心对象实践.md)

## 🚀 快速开始
1. 安装依赖: `pip install psutil requests`
2. 修改配置: 编辑 `config.ini` 文件，填入你的企业微信 Webhook 地址和告警阈值。
3. 运行脚本: 在 Linux 终端或 Git Bash 下执行 `./inspect.sh`
4. Docker 运行：
   `docker build -t my-inspect-tool:v1 .`
   `docker run --rm my-inspect-tool:v1`