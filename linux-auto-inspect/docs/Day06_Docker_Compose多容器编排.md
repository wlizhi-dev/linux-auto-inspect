# Day06 - Docker Compose 多容器编排

## 1. 实验目标
使用 Docker Compose 一键编排 Nginx、Redis、MySQL 和巡检工具容器，练习容器网络、数据卷、环境变量、健康检查以及按需运行 profile 工具容器。

## 2. 实验步骤
1. 安装 `docker-compose-plugin`，确认 `docker compose version` 正常。
2. 创建 `.env.example`、`.env`、`nginx/default.conf`、`html/index.html`、`docker-compose.yml`。
3. 使用 `docker compose up -d` 启动 Nginx、Redis、MySQL。
4. 使用 `docker compose ps` 查看状态，确认 MySQL 健康检查为 healthy。
5. 验证 Nginx、Redis、MySQL 服务连通性。
6. 使用 `docker compose --profile tools run --rm inspector` 在 Compose 网络内运行巡检工具。
7. 使用 `docker stats --no-stream` 查看 2C2G 云主机上的容器资源占用。

## 3. 运行结果

### 3.1 容器运行状态
MySQL 已通过健康检查，Nginx 和 Redis 均正常运行：

<img src="images/day06-compose-ps.png" alt="Docker Compose 容器状态" width="650">

```text
NAME             IMAGE           SERVICE   STATUS
inspect-mysql    mysql:8.0       mysql     Up 49 minutes (healthy)
inspect-nginx    nginx:alpine    nginx     Up 49 minutes
inspect-redis    redis:7-alpine  redis     Up 49 minutes
```

### 3.2 容器资源占用
在 2C2G 云主机上查看资源占用，MySQL 内存占用约 184.6MiB / 9.40%，整体资源可控：

<img src="images/day06-compose-stats.png" alt="Docker 容器资源占用" width="650">

```text
CONTAINER ID   NAME            CPU %   MEM USAGE / LIMIT    MEM %   NET I/O          BLOCK I/O         PIDS
756c8732fad7   inspect-nginx   0.00%   4.695MiB / 1.918GiB  0.24%   6.76kB / 4.89kB  7.4MB / 4.1kB     3
95cfcd06df82   inspect-redis   0.42%   5.859MiB / 1.918GiB  0.30%   1.95kB / 126B    10.8MB / 8.19kB   6
e47ddb7f809b   inspect-mysql   0.19%   184.6MiB / 1.918GiB  9.40%   2.1kB / 126B     73.4MB / 275MB    38
```

### 3.3 Compose 网络内运行巡检工具
通过 `--profile tools` 按需启动巡检容器，依赖的 MySQL 与 Redis 正常，巡检报告输出如下：

<img src="images/day06-compose-inspector.png" alt="Compose 网络内运行巡检工具" width="650">

```text
========================================
   Linux 自动化巡检报告
========================================
主机名: fc13ab0ef0e4
操作系统: Linux 5.15.0-190-generic
------------------------------
CPU 使用率: 5.0%
内存使用率: 37.5% (已用 0.72GB / 总计 1.92GB)
磁盘 / 使用率: 14.0% (已用 6.56GB / 总计 49.1GB)
------------------------------
✅ 所有指标正常，无需告警。
========================================
```

## 4. 踩坑与知识点记录

1. **Docker Compose 插件安装**
   Ubuntu 默认源找不到 `docker-compose-plugin`，需要添加 Docker 官方 APT 源或手动安装插件后使用 `docker compose`。

2. **容器间通过服务名通信**
   Docker Compose 默认创建独立 bridge 网络 `ops-net`，容器可通过 `mysql`、`redis`、`nginx` 服务名互相访问。

3. **MySQL 健康检查**
   通过 `healthcheck` 配合 `depends_on` 的 `condition: service_healthy`，确保 MySQL 真正可用后再启动依赖服务。

4. **Redis 密码大小写**
   第一次执行 `redis-cli -a` 时密码大小写写错，返回 `WRONGPASS`；修正后返回 `PONG`，说明密码校验生效。

5. **数据卷持久化**
   `redis_data` 和 `mysql_data` 数据卷用于持久化；`docker compose down` 不删卷，`docker compose down -v` 才会删除。

6. **敏感配置隔离**
   密码通过 `.env` 注入，`.env` 和 `config.ini` 已加入 `.gitignore`，不提交到 GitHub。

7. **2C2G 资源优化**
   MySQL 通过 `--innodb-buffer-pool-size=64M --performance_schema=OFF` 降低内存占用，实测约 184.6MiB，2C2G 云主机可稳定运行。

8. **Profile 按需运行**
   巡检容器设置 `profiles: ["tools"]`，默认不随 Compose 启动，需要时通过 `docker compose --profile tools run --rm inspector` 执行。