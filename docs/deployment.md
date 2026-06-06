# Deployment Guide

## Local Development

### Using Docker Compose

```bash
# Clone repository
git clone https://github.com/syedahtishamshahg/sham-ai.git
cd sham-ai

# Start services
docker-compose up

# Access services
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# API Docs: http://localhost:8000/docs
# PostgreSQL: localhost:5432
# Redis: localhost:6379
```

### Manual Setup

```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

## Production Deployment

### Prerequisites
- Kubernetes cluster (EKS, AKS, or GKE)
- Container registry (ECR, ACR, or GCR)
- PostgreSQL database
- Redis cluster
- Domain name and SSL certificate

### Steps

1. **Build and push Docker images**
```bash
docker build -t your-registry/sham-ai-backend:latest ./backend
docker build -t your-registry/sham-ai-frontend:latest ./frontend

docker push your-registry/sham-ai-backend:latest
docker push your-registry/sham-ai-frontend:latest
```

2. **Create Kubernetes manifests**
   - See `infrastructure/k8s/` directory

3. **Deploy to Kubernetes**
```bash
kubectl apply -f infrastructure/k8s/
```

4. **Configure ingress and SSL**
   - Set up NGINX or AWS ALB ingress
   - Configure SSL with Let's Encrypt

5. **Set up monitoring**
   - Deploy Prometheus and Grafana
   - Configure log aggregation
   - Set up alerts

## Environment Variables

Set the following environment variables for production:

```bash
ENVIRONMENT=production
DEBUG=false
DATABASE_URL=postgresql://user:password@prod-db.example.com/sham_ai
REDIS_URL=redis://prod-redis.example.com:6379
JWT_SECRET=your-super-secret-key
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
STRIPE_API_KEY=sk_live_...
```

## Scaling

### Horizontal Scaling
```bash
# Scale backend deployment
kubectl scale deployment sham-ai-backend --replicas=10

# Auto-scaling
kubectl autoscale deployment sham-ai-backend --min=3 --max=20 --cpu-percent=80
```

### Database Scaling
- Read replicas for read-heavy workloads
- Sharding for horizontal partitioning
- Connection pooling

## Monitoring

### Prometheus
- Collect metrics from application
- Store time-series data
- Create custom dashboards

### Grafana
- Visualize metrics
- Create alerts
- Track KPIs

### Sentry
- Error tracking
- Performance monitoring
- Release management

## Backup and Recovery

- Daily database backups
- S3 backup storage
- Point-in-time recovery
- Multi-region backup

## Updates and Rollback

```bash
# Rolling update
kubectl set image deployment/sham-ai-backend sham-ai-backend=your-registry/sham-ai-backend:v1.1.0 --record

# Rollback if needed
kubectl rollout undo deployment/sham-ai-backend
```
