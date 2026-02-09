# Contributing to Medical Audio SOAP Note Generation

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/medical-audio-soap-note-generation.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Make your changes
5. Test your changes
6. Commit: `git commit -m "Add: descriptive commit message"`
7. Push: `git push origin feature/your-feature-name`
8. Open a Pull Request

## Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest black flake8 mypy
```

## Code Style

- Follow PEP 8 guidelines
- Use `black` for code formatting: `black .`
- Use `flake8` for linting: `flake8 src/`
- Add type hints where appropriate
- Write docstrings for all functions and classes

## Testing

Before submitting a PR, ensure:
- All existing tests pass
- New functionality includes tests
- Code coverage remains high

```bash
pytest tests/
```

## Commit Messages

Use clear, descriptive commit messages:
- `Add: new feature description`
- `Fix: bug description`
- `Update: modification description`
- `Docs: documentation changes`
- `Refactor: code restructuring`

## Pull Request Guidelines

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Update README.md if needed
5. Reference related issues

## Areas for Contribution

- **Audio Processing**: Improve denoising and segmentation algorithms
- **Model Performance**: Optimize NER and classification accuracy
- **Documentation**: Add examples, tutorials, or improve clarity
- **Testing**: Expand test coverage
- **Features**: Real-time processing, multi-language support, etc.

## Questions?

Open an issue for:
- Bug reports
- Feature requests
- General questions

## Code of Conduct

- Be respectful and constructive
- Welcome newcomers
- Focus on technical merit
- Maintain professionalism

Thank you for contributing!
