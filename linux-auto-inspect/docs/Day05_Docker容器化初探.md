# Day05 - Docker 容器化初探

## 1. 实验目标
在腾讯云 Ubuntu 服务器上安装 Docker，配置国内镜像加速器，运行基础容器，并将本地巡检脚本打包为 Docker 镜像运行，理解容器与宿主机的环境隔离。

## 2. 环境与步骤
- 环境：腾讯云 Ubuntu 22.04，Docker
- 步骤：
  1. 安装 Docker 并启动服务，将 `ubuntu` 用户加入 `docker` 组。
  2. 配置 `/etc/docker/daemon.json` 国内镜像加速器，解决拉取镜像超时问题。
  3. 运行 `hello-world` 和 `nginx` 容器验证 Docker 正常工作。
  4. 编写 `Dockerfile`，将 `check_health.py` 和 `config.ini.example` 打包为镜像。
  5. 使用 `docker build` 构建 `my-inspect-tool:v1`，并用 `docker run` 运行容器。

## 3. Dockerfile 内容

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY check_health.py config.ini.example ./
RUN pip install --no-cache-dir psutil requests

RUN cp config.ini.example config.ini

CMD ["python", "check_health.py"]
```

## 4. 运行结果

```text
Successfully built 199645168c5c
Successfully tagged my-inspect-tool:v1

========================================
   Linux 自动化巡检报告
========================================
主机名: db1b45ba757c
操作系统: Linux 5.15.0-190-generic
------------------------------
CPU 使用率: 0.5%
内存使用率: 29.1% (已用 0.56GB / 总计 1.92GB)
磁盘 / 使用率: 10.7% (已用 5.04GB / 总计 49.1GB)
------------------------------
✅ 所有指标正常，无需告警。
========================================
```

## 5. 踩坑与知识点记录

1. **Docker 拉取镜像失败**
   运行 `docker run hello-world` 时提示本地找不到镜像且拉取失败。通过配置 `/etc/docker/daemon.json` 中的国内镜像加速地址并重启 Docker 解决。

2. **容器内主机名为什么是随机字符**
   容器内显示主机名为 `db1b45ba757c`，这是 Docker 默认使用容器 ID 的前 12 位作为容器主机名，说明容器拥有独立的 UTS Namespace，与宿主机环境隔离。
   可通过 `docker run --hostname tencent-cloud-01` 指定容器主机名。

3. **容器资源视角与宿主机不同**
   容器内看到的内存总计约 1.92GB、磁盘约 49.1GB，说明容器看到的是隔离后的资源视角，并不是宿主机完整硬件视角。后续做集群监控应使用 Prometheus + node_exporter / cAdvisor 这类专业方案。