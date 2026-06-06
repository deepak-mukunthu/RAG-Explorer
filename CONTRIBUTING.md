# Contributing to RAG Exploration Platform

Thank you for considering contributing to the RAG Exploration Platform! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for all contributors.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue on GitHub with:
- A clear, descriptive title
- Detailed steps to reproduce the issue
- Expected behavior vs. actual behavior
- Screenshots if applicable
- Your environment (OS, Python version, Node version)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:
- A clear, descriptive title
- Detailed explanation of the proposed functionality
- Why this enhancement would be useful
- Possible implementation approach (if you have ideas)

### Pull Requests

1. **Fork the Repository**
   ```bash
   git clone https://github.com/yourusername/RAG-Exploration.git
   cd RAG-Exploration
   ```

2. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

3. **Make Your Changes**
   - Follow the existing code style
   - Add tests if applicable
   - Update documentation as needed

4. **Test Your Changes**
   - Backend: Run tests if available
   - Frontend: Ensure the app builds and runs
   - Test manually with different configurations

5. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "Add feature: brief description"
   ```
   
   Use clear, descriptive commit messages:
   - `Add feature: description`
   - `Fix bug: description`
   - `Update docs: description`
   - `Refactor: description`

6. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Open a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Select your branch
   - Fill in the PR template with details

## Development Setup

### Backend Development

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend Development

```bash
cd frontend
npm install
npm start
```

## Code Style

### Python (Backend)
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write docstrings for functions and classes
- Keep functions focused and concise

### JavaScript/React (Frontend)
- Use functional components with hooks
- Follow React best practices
- Use meaningful variable and function names
- Keep components modular and reusable

## Testing

Before submitting a PR:
- Test all affected functionality manually
- Ensure the application starts without errors
- Test with different configurations (chunking, embeddings, retrieval)
- Test both with and without API keys

## Documentation

When adding new features:
- Update README.md if it affects user-facing functionality
- Update ARCHITECTURE.md for architectural changes
- Add inline comments for complex logic
- Update API documentation if endpoints change

## Areas for Contribution

Here are some areas where contributions are especially welcome:

### High Priority
- [ ] Unit tests for backend services
- [ ] Integration tests for API endpoints
- [ ] Frontend component tests
- [ ] Docker and Docker Compose setup
- [ ] Performance optimization
- [ ] Error handling improvements

### Features
- [ ] Additional document formats (CSV, Excel, HTML)
- [ ] Advanced chunking strategies
- [ ] Multi-modal support (images, tables)
- [ ] Conversation history
- [ ] Batch processing
- [ ] Export/import configurations
- [ ] Evaluation metrics and benchmarking

### UI/UX
- [ ] Dark mode
- [ ] Responsive design improvements
- [ ] Better visualizations
- [ ] Accessibility improvements
- [ ] Loading states and progress indicators

### Documentation
- [ ] Video tutorials
- [ ] More example configurations
- [ ] Deployment guides (AWS, Azure, GCP, Docker)
- [ ] API documentation (Swagger/OpenAPI)
- [ ] Troubleshooting guides

## Questions?

If you have questions about contributing, feel free to:
- Open a discussion on GitHub
- Comment on relevant issues
- Reach out to maintainers

Thank you for contributing! 🎉
