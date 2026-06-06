# Sham AI - Next-Generation All-in-One AI Platform

🚀 **The Future of AI**: ChatGPT + Gemini + Claude + Grok + Perplexity + DeepSeek combined into one powerful, intelligent, and beautiful AI operating system.

## Vision

Sham AI is an enterprise-grade, multi-modal AI platform that integrates the strongest features from leading AI services into a unified ecosystem.

### Core Capabilities
- 🤖 Advanced Conversational AI with long-context memory
- 🧠 Deep Reasoning Mode for complex problem-solving
- 🔍 Research Mode with live web search and citations
- 🤝 Agent Mode for autonomous task execution
- 💻 Advanced Coding Assistant (15+ languages)
- 🎨 Multimodal AI (images, videos, audio, documents)
- 🔧 AI-powered tools (search, workspace, browser, data analysis)
- 📱 Mobile-first with iOS, Android, and desktop apps
- 🏢 Enterprise-ready with SSO, RBAC, and compliance
- ⚡ Ultra-fast, scalable, and secure by design

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 14+
- Redis 7+
- Docker (optional)

### Installation with Docker Compose

```bash
# Clone repository
git clone https://github.com/syedahtishamshahg/sham-ai.git
cd sham-ai

# Start all services
docker-compose up

# Services will be available at:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
# Database: localhost:5432
# Redis: localhost:6379
```

### Manual Installation

```bash
# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# Frontend setup
cd ../frontend
npm install
cp .env.example .env.local

# Start services
cd ../backend && python -m uvicorn app.main:app --reload
cd ../frontend && npm run dev
```

## Project Structure

```
sham-ai/
├── frontend/                 # Next.js + React UI
├── backend/                  # FastAPI + Python services
├── infrastructure/           # Docker, K8s, deployment
├── docs/                     # Documentation
└── scripts/                  # Utilities
```

## Technology Stack

### Frontend
- **Framework**: Next.js 14+ with React 18+
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Animations**: Framer Motion
- **State**: Zustand

### Backend
- **Runtime**: Python 3.11+
- **Framework**: FastAPI
- **Database**: PostgreSQL + SQLAlchemy
- **Cache**: Redis
- **Job Queue**: Celery

### AI Layer
- **LLM Integration**: OpenAI, Anthropic, DeepSeek
- **Orchestration**: LangChain
- **Agents**: ReAct pattern
- **Vector DB**: Pinecone/Weaviate

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Kubernetes
- **Cloud**: AWS/Azure
- **CDN**: Cloudflare

## API Documentation

Once backend is running, visit: `http://localhost:8000/docs`

### Key Endpoints

```
POST   /api/auth/signup         - Register new user
POST   /api/auth/login          - User login
POST   /api/chat/message        - Send message
POST   /api/chat/stream         - Stream response
POST   /api/research/search     - Research query
POST   /api/code/generate       - Generate code
POST   /api/images/analyze      - Analyze image
POST   /api/agents/create       - Create AI agent
GET    /api/admin/analytics     - Platform analytics
```

## Features

### 🧠 Chat & Conversations
- Real-time message streaming
- Long-context memory
- Multi-turn reasoning
- Personalized responses
- Custom instructions

### 🔬 Research Mode
- Live web search
- Multi-source aggregation
- Citation management
- Report generation
- PDF exports

### 💻 Code Assistant
- Code generation
- Code review
- Debugging
- Refactoring
- Multi-language support:
  - Python, JavaScript, TypeScript
  - React, Next.js, Node.js
  - PHP, Laravel, Django
  - FastAPI, Flutter, Java
  - C#, Go, Rust, SQL

### 🎨 Multimodal AI
- Image analysis & understanding
- Image generation from text
- Video analysis & generation
- Audio/Speech processing
- Document intelligence

### 🤖 AI Agents
- Autonomous task execution
- Multi-step workflows
- Tool calling
- Task planning & monitoring
- Agent memory management

## Security

- End-to-end encryption
- OAuth 2.0 + JWT authentication
- Role-based access control (RBAC)
- 2-factor authentication (2FA)
- Rate limiting & DDoS protection
- SQL injection prevention
- XSS protection
- CORS security
- Audit logging

## Enterprise Features

- Team workspaces
- SSO integration
- Fine-grained permissions
- Usage analytics
- Custom models support
- Private deployments
- API access & billing

## Development Roadmap

### Phase 1: MVP (Months 1-3)
- [x] Project structure
- [ ] Basic chat interface
- [ ] Single LLM integration
- [ ] Authentication
- [ ] Database setup

### Phase 2: Core Features (Months 4-6)
- [ ] Multi-LLM routing
- [ ] Web search integration
- [ ] Code assistant
- [ ] Image understanding
- [ ] Research mode

### Phase 3: Advanced Features (Months 7-12)
- [ ] Agent system
- [ ] Image generation
- [ ] Video support
- [ ] Voice capabilities
- [ ] Enterprise features

### Phase 4: Scale & Polish (Months 13+)
- [ ] Mobile apps (iOS/Android)
- [ ] Admin dashboard
- [ ] Advanced analytics
- [ ] Performance optimization
- [ ] Global deployment

## Configuration

### Backend Environment (.env)
```
DATABASE_URL=postgresql://user:password@localhost/sham_ai
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=sk-your-key
ANTHROPIC_API_KEY=sk-ant-your-key
DEEPSEEK_API_KEY=your-key
JWT_SECRET=your-secret-key
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
STRIPE_API_KEY=sk_live_your-key
```

### Frontend Environment (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## Deployment

### Docker Compose (Development)
```bash
docker-compose -f docker-compose.yml up
```

### Kubernetes (Production)
```bash
kubectl apply -f infrastructure/k8s/
```

See `docs/deployment.md` for detailed deployment instructions.

## Contributing

We welcome contributions! Please see `CONTRIBUTING.md` for guidelines.

## License

MIT License - See LICENSE file for details

## Support

- 📧 Email: support@sham-ai.com
- 💬 Discord: [Join our community](https://discord.gg/shamAI)
- 📚 Docs: https://docs.sham-ai.com
- 🐛 Issues: https://github.com/syedahtishamshahg/sham-ai/issues

---

**Built with ❤️ by the Sham AI team**

*The future of AI is here. Welcome to Sham AI.*
