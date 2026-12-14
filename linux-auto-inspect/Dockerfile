# 1. 使用官方轻量级 Python 镜像作为基础
FROM python:3.11-slim

# 2. 设置工作目录
WORKDIR /app

# 3. 复制依赖文件并安装
COPY check_health.py config.ini.example ./
RUN pip install --no-cache-dir psutil requests

# 4. 把示例配置复制成真实配置（实际运行时可以通过挂载覆盖）
RUN cp config.ini.example config.ini

# 5. 容器启动时运行脚本
CMD ["python", "check_health.py"]