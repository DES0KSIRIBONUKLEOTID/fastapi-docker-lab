# Lab 8 — Kubernetes (kind)

Local single-node cluster for the FastAPI image from lab 7. No cloud resources.

## 1. Cluster

```powershell
kind create cluster --name lab8 --wait 180s
kubectl config current-context   # must be kind-lab8
```

## 2. Images

`fastapi-lab:lab7` is the image left after lab 7 (GHCR `sha-2e7e490…` tagged locally).
`fastapi-lab:lab8-v2` is the same image with another tag, used for the rolling update and the preview environment.

```powershell
docker tag fastapi-lab:lab7 fastapi-lab:lab8-v2
kind load docker-image fastapi-lab:lab7 --name lab8
kind load docker-image fastapi-lab:lab8-v2 --name lab8
```

Pods use `imagePullPolicy: Never`, so images must be loaded into the kind node first.

## 3. Apply

```powershell
kubectl apply -f k8s/lab8/namespace.yaml
kubectl apply -f k8s/lab8/deployment.yaml
kubectl apply -f k8s/lab8/service.yaml
kubectl apply -f k8s/lab8/preview-deployment.yaml
kubectl apply -f k8s/lab8/preview-service.yaml
kubectl rollout status deployment/fastapi -n lab8
kubectl rollout status deployment/fastapi-preview -n lab8
```

- `fastapi`: 3 replicas, `fastapi-lab:lab7`, `RELEASE_VERSION=v1`, Service `fastapi:80`.
- `fastapi-preview`: 2 replicas, `fastapi-lab:lab8-v2`, `RELEASE_VERSION=preview`, Service `fastapi-preview:80`.
- Probes (startup, readiness, liveness) use `GET /health` on port 8000.

## 4. Access

```powershell
kubectl port-forward -n lab8 svc/fastapi 8088:80
curl.exe -i http://127.0.0.1:8088/health
```

## 5. Cleanup

```powershell
kubectl --context kind-lab8 delete namespace lab8
kind delete cluster --name lab8
```
