# Contributing to Location-Based Service Finder

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Help others succeed
- Focus on the code, not the person

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork:** `git clone https://github.com/YOUR_USERNAME/locfin.git`
3. **Create a feature branch:** `git checkout -b feature/your-feature-name`
4. **Set up development environment** following the Quick Start Guide

## Development Workflow

### Backend Development

1. **Follow PEP 8 style guide**
2. **Add type hints** to functions
3. **Write docstrings** for functions and classes
4. **Run linting:** `flake8 backend/`
5. **Add tests** for new features

```python
def find_nearby_services(
    latitude: float,
    longitude: float,
    service_type: str,
    radius_km: float = 5.0
) -> List[Service]:
    """
    Find services nearby given coordinates.
    
    Args:
        latitude: User's latitude
        longitude: User's longitude
        service_type: Type of service to search for
        radius_km: Search radius in kilometers
        
    Returns:
        List of nearby services
    """
    # Implementation here
    pass
```

### Frontend Development

1. **Follow React best practices**
2. **Use functional components** with hooks
3. **Add PropTypes** or TypeScript types
4. **Keep components small** and focused
5. **Use meaningful variable names**

```jsx
const SearchBar = ({ onSearch, serviceTypes }) => {
  const [latitude, setLatitude] = useState('');
  const [longitude, setLongitude] = useState('');
  
  return (
    <div className="search-container">
      {/* Component JSX */}
    </div>
  );
};
```

## Testing

### Backend Tests

```bash
cd backend
pip install pytest pytest-cov
pytest --cov=./ --cov-report=html
```

### Frontend Tests

```bash
cd frontend
npm install --save-dev @testing-library/react @testing-library/jest-dom
npm test
```

## Commit Guidelines

- Use clear, descriptive commit messages
- Start with a verb: "Add", "Fix", "Update", "Remove"
- Reference issues when applicable: "Fixes #123"
- Keep commits focused and atomic

Examples:
```
git commit -m "Add distance calculation utility function"
git commit -m "Fix service search filtering by type"
git commit -m "Update API documentation for locations endpoint"
```

## Pull Request Process

1. **Update** your branch with latest `main`: `git pull origin main`
2. **Push** to your fork: `git push origin feature/your-feature-name`
3. **Create PR** on GitHub with:
   - Clear title describing changes
   - Description of what changed and why
   - Reference to related issues
   - Screenshots for UI changes

### PR Template

```markdown
## Description
Brief description of the changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Related Issues
Closes #(issue number)

## Testing
Describe testing performed

## Screenshots (if applicable)
Add screenshots of UI changes
```

## Code Review Guidelines

- Reviews are constructive and respectful
- Focus on the code, not the person
- Approve when changes meet quality standards
- Request changes if issues need addressing
- Use "Approve" or "Request Changes" appropriately

## Documentation

- Update README for new features
- Add docstrings to functions
- Update API documentation
- Create guides for complex features
- Include examples in documentation

## Reporting Issues

### Bug Report

```markdown
**Description:**
Clear description of the bug

**Steps to Reproduce:**
1. Step one
2. Step two
3. Expected vs Actual behavior

**Environment:**
- OS: Windows/Mac/Linux
- Browser: Chrome/Firefox
- Version: 1.0.0
```

### Feature Request

```markdown
**Description:**
Clear description of the feature

**Use Case:**
Why this feature would be useful

**Proposed Solution:**
How you envision this working

**Alternatives Considered:**
Other approaches if any
```

## Development Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e ".[dev]"
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Database

```bash
docker-compose up -d mysql
# Initialize schema
docker-compose exec mysql mysql -u root -ppassword locfin < deploy/database/schema.sql
```

## Style Guide

### Python
- Follow PEP 8
- Use Black for formatting
- Type hints for all functions
- Docstrings for public functions

### JavaScript/React
- Use ES6+ syntax
- Follow Prettier formatting
- Meaningful component names
- Props validation with PropTypes

### CSS
- Use Tailwind CSS classes
- Organize by component
- Maintain consistency

## Release Process

1. Update version numbers
2. Update CHANGELOG
3. Create release branch
4. Tag release
5. Deploy to production

## Support

- **Questions:** Use GitHub Discussions
- **Bugs:** Open an Issue
- **Security:** Email security@example.com

## License

By contributing, you agree that your contributions will be licensed under the project's license.

Thank you for contributing! 🎉
