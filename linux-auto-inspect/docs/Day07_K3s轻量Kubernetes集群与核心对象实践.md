# Day07 - K3s 轻量 Kubernetes 集群与核心对象实践

## 1. 实验目标
在 2C2G 腾讯云 Ubuntu 主机上安装 K3s 轻量 Kubernetes 集群，配置国内镜像加速与 kubeconfig 权限，通过 YAML 部署 Nginx 的 ConfigMap、Secret、Deployment、Service（NodePort），并练习 `kubectl` 常用排查命令。

## 2. 实验步骤
1. 停止 Day06 的 Docker Compose 容器释放内存（保留数据卷）。
2. 配置 `/etc/rancher/k3s/registries.yaml` 国内镜像源，安装 K3s 并关闭 Traefik。
3. 复制 `/etc/rancher/k3s/k3s.yaml` 到 `~/.kube/config`，配置 `KUBECONFIG` 环境变量。
4. 编写并应用 `k8s/` 下的 4 个 YAML：ConfigMap、Secret、Deployment、Service。
5. 解决 containerd 拉取 `nginx:alpine` 超时问题后，确认 Pod 全部 Running。
6. 使用 `kubectl get/describe/logs/events/exec` 和 `curl` 验证服务。

## 3. 核心 YAML 说明
- `nginx-configmap.yaml`：通过 ConfigMap 注入自定义 `index.html`
- `nginx-secret.yaml`：通过 Secret 注入 `DEMO_PASSWORD`
- `nginx-deployment.yaml`：2 副本 Deployment，配置 requests/limits 与卷挂载
- `nginx-service.yaml`：NodePort Service，暴露 30080 端口

## 4. 运行结果

### 4.1 集群节点就绪

<img src="images/day07-kubectl-nodes.png" alt="K3s 节点就绪" width="650">

```text
NAME             STATUS   ROLES           AGE     VERSION
vm-0-13-ubuntu   Ready    control-plane   107m    v1.37.3+k3s1
```

### 4.2 Pod 运行状态

<img src="images/day07-pods-running.png" alt="nginx Pod 运行状态" width="650">

```text
NAME                          READY   STATUS    RESTARTS   AGE     IP          NODE
nginx-demo-94fcf4985-9mflt    1/1     Running   0          6m53s   10.42.0.7   vm-0-13-ubuntu
nginx-demo-94fcf4985-bq4sx    1/1     Running   0          6m53s   10.42.0.6   vm-0-13-ubuntu
```

### 4.3 Secret 注入验证

<img src="images/day07-secret-env.png" alt="Secret 环境变量验证" width="650">

```text
DEMO_PASSWORD=K8sDemo123456
```

### 4.4 NodePort 访问验证

<img src="images/day07-nodeport-curl.png" alt="NodePort 访问 Nginx" width="650">

```text
<h1>K3s Kubernetes 实验成功</h1>
```

## 5. 踩坑与知识点记录

1. **kubectl 权限报错**
   `kubectl get nodes` 报 `open /etc/rancher/k3s/k3s.yaml: permission denied`。
   **解决**：复制到 `~/.kube/config` 并设置 `export KUBECONFIG=~/.kube/config`。

2. **Ubuntu 默认源没有 kubectl 包**
   `apt install kubectl` 找不到包；K3s 自带 kubectl，配置好 kubeconfig 后直接使用即可。

3. **Pod 卡在 ContainerCreating / 镜像拉取 context canceled**
   K3s 使用 containerd，不读取 Docker 的 `daemon.json`，只读取 `/etc/rancher/k3s/registries.yaml`。
   **解决**：配置国内镜像源并 `sudo systemctl restart k3s`，再用 `sudo k3s crictl pull docker.io/library/nginx:alpine` 验证镜像拉取，成功后 Pod 自动 Running。

4. **2C2G 资源优化**
   先停掉 MySQL/Redis Compose 容器释放内存；K3s 安装时 `--disable traefik` 节省资源并避免 80 端口冲突；Pod 设置 requests/limits。

5. **常用排查命令**
   `kubectl get pods -o wide`、`kubectl describe pod -l app=nginx-demo`、`kubectl logs`、`kubectl get events --sort-by=.lastTimestamp`。