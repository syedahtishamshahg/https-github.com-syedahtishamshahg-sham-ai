# Contributing to Sham AI

We welcome contributions from the community! Here's how to get started.

## Code of Conduct

Be respectful and inclusive. Discrimination or harassment will not be tolerated.

## Getting Started

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add amazing feature'`)
5. Push to the branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

## Development Setup

```bash
# Clone repo
git clone https://github.com/syedahtishamshahg/sham-ai.git
cd sham-ai

# Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install

# Run
npm run dev
```

## Code Style

- Backend: Black, isort, mypy, flake8
- Frontend: Prettier, ESLint
- Use TypeScript/type hints
- Add docstrings
- Write tests

## Testing

```bash
# Backend
pytest

# Frontend
npm test
```

## Pull Request Process

1. Update README.md with changes if needed
2. Add tests for new features
3. Ensure all tests pass
4. Request review from maintainers
5. Address feedback
6. Merge when approved

## Issues

- Use clear titles
- Provide minimal reproduction
- Include environment details
- Add screenshots if relevant

## Questions?

Open a discussion or reach out in our community channels.
