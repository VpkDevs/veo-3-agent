# VEO-3 AUTONOMOUS AGENT - DEPLOYMENT GUIDE

## 🚀 Quick Deployment

### Local Deployment

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Run Agent**
```bash
# Interactive mode
python veo3_agent_core.py

# Quick start examples
python quickstart.py

# All examples
python veo3_examples.py all
```

3. **Run Tests**
```bash
python test_agent.py
```

---

## 🌐 API Server Deployment

### Local API Server

```bash
# Start API server
python veo3_api.py

# Or with environment variables
VEO3_API_PORT=8000 VEO3_DEV_MODE=true python veo3_api.py
```

### Production API Server

```bash
# Set API key
export VEO3_API_KEY="your-secure-api-key-here"

# Production settings
export VEO3_API_HOST="0.0.0.0"
export VEO3_API_PORT="5000"
export VEO3_DEBUG="false"

# Start server
python veo3_api.py
```

### Using Gunicorn (Production)

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 veo3_api:app
```

---

## 🐳 Docker Deployment

### Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV VEO3_API_HOST=0.0.0.0
ENV VEO3_API_PORT=5000

EXPOSE 5000

CMD ["python", "veo3_api.py"]
```

### Build and Run

```bash
# Build image
docker build -t veo3-agent .

# Run container
docker run -p 5000:5000 -e VEO3_API_KEY=your-key veo3-agent
```

### Docker Compose

```yaml
version: '3.8'

services:
  veo3-agent:
    build: .
    ports:
      - "5000:5000"
    environment:
      - VEO3_API_KEY=${VEO3_API_KEY}
      - VEO3_API_HOST=0.0.0.0
      - VEO3_API_PORT=5000
    restart: unless-stopped
```

---

## ☁️ Cloud Deployment

### AWS Elastic Beanstalk

1. Install EB CLI:
```bash
pip install awsebcli
```

2. Initialize:
```bash
eb init -p python-3.10 veo3-agent
```

3. Create environment:
```bash
eb create veo3-env
```

4. Deploy:
```bash
eb deploy
```

### Google Cloud Run

1. Build and push:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/veo3-agent
```

2. Deploy:
```bash
gcloud run deploy veo3-agent \
  --image gcr.io/PROJECT_ID/veo3-agent \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Heroku

1. Create Procfile:
```
web: python veo3_api.py
```

2. Deploy:
```bash
heroku create veo3-agent
git push heroku main
```

---

## 🔒 Security Configuration

### API Key Management

**Development:**
```bash
export VEO3_DEV_MODE=true  # Disables authentication
```

**Production:**
```bash
# Generate secure key
export VEO3_API_KEY=$(python -c "import secrets; print(secrets.token_urlsafe(32))")
```

### Environment Variables

Create `.env` file:
```bash
VEO3_API_KEY=your-secure-key-here
VEO3_API_HOST=0.0.0.0
VEO3_API_PORT=5000
VEO3_DEBUG=false
VEO3_DEV_MODE=false
```

Load with python-dotenv:
```bash
pip install python-dotenv
```

---

## 📊 Monitoring & Logging

### Basic Logging

Add to `veo3_api.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('veo3_agent.log'),
        logging.StreamHandler()
    ]
)
```

### Health Monitoring

Monitor endpoint:
```bash
curl http://localhost:5000/health
```

### Performance Tracking

Get statistics:
```bash
curl -H "X-API-Key: your-key" http://localhost:5000/stats
```

---

## 🔄 Continuous Deployment

### GitHub Actions

`.github/workflows/deploy.yml`:
```yaml
name: Deploy Veo-3 Agent

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: pip install -r requirements.txt
    
    - name: Run tests
      run: python test_agent.py
    
    - name: Deploy to production
      run: |
        # Your deployment commands here
        echo "Deploy successful"
```

---

## 🧪 Testing in Production

### API Testing

```bash
# Health check
curl http://your-domain/health

# Generate prompt
curl -X POST http://your-domain/generate \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-key" \
  -d '{
    "user_request": "Test video description",
    "domain": "corporate"
  }'

# Get statistics
curl -H "X-API-Key: your-key" http://your-domain/stats
```

---

## 📈 Scaling

### Horizontal Scaling

Use load balancer with multiple instances:

**Nginx config:**
```nginx
upstream veo3_backend {
    server 127.0.0.1:5000;
    server 127.0.0.1:5001;
    server 127.0.0.1:5002;
}

server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://veo3_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Vertical Scaling

Increase Gunicorn workers:
```bash
gunicorn -w 8 -b 0.0.0.0:5000 veo3_api:app
```

---

## 🛠️ Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Change port
export VEO3_API_PORT=8000
python veo3_api.py
```

**Import Errors:**
```bash
# Ensure in correct directory
cd "veo agent"
python veo3_api.py
```

**API Key Issues:**
```bash
# Development mode
export VEO3_DEV_MODE=true
python veo3_api.py
```

---

## 📚 Additional Resources

- **Agent Documentation**: README.md
- **API Documentation**: http://localhost:5000/docs
- **Framework Documentation**: https://github.com/snubroot/Veo-3-Meta-Framework
- **Examples**: veo3_examples.py
- **Tests**: test_agent.py

---

## 🎯 Production Checklist

- [ ] Install dependencies
- [ ] Run test suite
- [ ] Set secure API key
- [ ] Configure environment variables
- [ ] Enable logging
- [ ] Set up monitoring
- [ ] Configure firewall
- [ ] Enable HTTPS
- [ ] Test all endpoints
- [ ] Set up backups
- [ ] Configure auto-restart
- [ ] Document deployment

---

**Ready to deploy your Veo-3 Autonomous Agent!** 🚀
