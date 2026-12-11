# Linux 生产级自动化巡检与告警工具

本项目基于 Python 和 Shell 开发，用于自动化采集 Linux 服务器的 CPU、内存、磁盘等指标，并支持钉钉/企业微信告警。

## 🛠 技术栈
- Python 3
- psutil (系统指标采集)
- Shell (后续补充)

## 📈 当前进度
- [x] 项目初始化
- [x] 编写基础指标采集脚本 (Day01)
- [x] 增加阈值判断与 Webhook 告警 (Day02)
- [ ] 增加多机批量巡检功能

## 📖 实验记录
- [Day01 - 基础巡检脚本指标采集](docs/Day01_巡检脚本基础指标采集.md)
- [Day02 - 巡检脚本告警功能](docs/Day02_巡检脚本告警功能.md)

## 🚀 快速开始
1. 安装依赖: `pip install psutil`
2. 运行脚本: `python inspect.py`