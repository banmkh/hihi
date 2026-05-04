# Lab 6: End-to-End MLOps System

Pipeline MLOps hoàn chỉnh cho Iris dataset sử dụng Airflow + MLflow + Docker + Kubernetes.

## Kiến trúc

```
Data Pipeline → Training Pipeline → Deployment → Monitoring
     ↑                ↑                ↑             ↑
data_pipeline.py   train.py        serve.py      monitor.py
  (Airflow)        (MLflow)        (Flask)       (drift check)
```

## Cấu trúc project

```
├── dags/pipeline.py              # Airflow DAG
├── src/
│   ├── data_pipeline.py          # 1. Data pipeline
│   ├── train.py                  # 2. Training pipeline
│   ├── serve.py                  # 3. Deployment (Flask API)
│   └── monitor.py                # 4. Monitoring
├── k8s/
│   ├── deployment.yaml           # Kubernetes Deployment
│   └── service.yaml              # Kubernetes Service
├── .github/workflows/ci_cd.yml   # 5. CI/CD
├── docker-compose.yml            # Local stack
├── Dockerfile                    # Image cho API
└── requirements.txt
```

## Yêu cầu

- Docker & Docker Compose
- kubectl (để deploy lên Kubernetes)
- Python 3.9+

## Chạy local

### 1. Khởi động toàn bộ stack

```bash
docker-compose up
```

| Service  | URL                   | Tài khoản     |
|----------|-----------------------|---------------|
| Airflow  | http://localhost:8080 | admin / admin |
| MLflow   | http://localhost:5000 | —             |
| API      | http://localhost:5001 | —             |

### 2. Chạy pipeline thủ công (không dùng Docker)

```bash
pip install -r requirements.txt

# Bước 1: Tạo dữ liệu
python src/data_pipeline.py

# Bước 2: Train model
python src/train.py

# Bước 3: Khởi động API
python src/serve.py
```

## Các thành phần

### 1. Data Pipeline (`src/data_pipeline.py`)
Tải Iris dataset từ scikit-learn và lưu thành `data/iris.csv`.

### 2. Training Pipeline (`src/train.py`)
Huấn luyện RandomForestClassifier, log params/metrics/model lên MLflow, đăng ký model với tên `iris`.

### 3. Deployment (`src/serve.py`)
Flask API load model từ MLflow Model Registry.

**Kiểm tra sức khỏe:**
```bash
curl http://localhost:5001/health
```

**Dự đoán:**
```bash
curl -X POST http://localhost:5001/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
```

Response:
```json
{"prediction": 0}
```

> Nhãn: 0 = setosa, 1 = versicolor, 2 = virginica

### 4. Monitoring (`src/monitor.py`)
Phát hiện data drift bằng cách theo dõi phân phối các nhãn dự đoán. Cảnh báo khi một lớp chiếm > 90%.

```bash
python src/monitor.py
```

### 5. CI/CD (`.github/workflows/ci_cd.yml`)
3 jobs chạy tuần tự khi push lên nhánh `main`:

```
test → build-push → deploy
```

| Job         | Mô tả                                      |
|-------------|--------------------------------------------|
| test        | Chạy data pipeline + training              |
| build-push  | Build Docker image, push lên Docker Hub    |
| deploy      | `kubectl apply` lên Kubernetes cluster     |

**Cần thêm secrets vào GitHub repository:**
- `DOCKER_USERNAME`
- `DOCKER_PASSWORD`

## Deploy lên Kubernetes

```bash
# Build image
docker build -t <username>/iris-api:latest .
docker push <username>/iris-api:latest

# Deploy
kubectl apply -f k8s/

# Kiểm tra
kubectl get pods
kubectl get service iris-api-service
```

## Airflow DAG

DAG `mlops_iris` chạy hàng ngày (`@daily`):

```
data_pipeline  →  train
```

Kích hoạt thủ công trên Airflow UI hoặc:

```bash
airflow dags trigger mlops_iris
```
