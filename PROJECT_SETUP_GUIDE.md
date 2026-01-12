# Complete Python Project Setup Guide

Follow these steps in order to create a new Python project from scratch.

## Step 1: Create Project Folder Structure

Create a new folder for your project, then create these subfolders and files:

```
your-project-name/
  ├── src/              ← Create this folder (for your source code)
  ├── tests/            ← Create this folder (for your tests)
  ├── requirements.txt  ← Create this empty file
  └── README.md         ← Create this file (optional but recommended)
```

**In PowerShell:**
```powershell
# Navigate to where you want to create the project
cd C:\Learning\Python

# Create project folder
mkdir your-project-name
cd your-project-name

# Create subfolders
mkdir src
mkdir tests

# Create empty files
New-Item requirements.txt
New-Item README.md
```

---

## Step 2: Create Virtual Environment

**In PowerShell (from your project root):**
```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\activate
```

You should see `(.venv)` appear in your prompt. **Always activate the virtual environment before working on your project.**

---

## Step 3: Create Package Files

### 3a. Create `src/__init__.py`
Create an empty file `src/__init__.py` (or add a comment). This makes `src` a Python package.

**In PowerShell:**
```powershell
New-Item src\__init__.py
```

**Or create manually:** Just create an empty file named `__init__.py` inside the `src` folder.

### 3b. Create `pytest.ini`
Create `pytest.ini` in your project root with this content:

```ini
[pytest]
pythonpath = .
```

This tells pytest where to find your `src` module.

**In PowerShell:**
```powershell
@"
[pytest]
pythonpath = .
"@ | Out-File -FilePath pytest.ini -Encoding utf8
```

---

## Step 4: Install Dependencies

**In PowerShell (with venv activated):**

### 4a. Install Testing Framework
```powershell
pip install pytest
```

### 4b. Install Common Development Dependencies (Optional but Recommended)
```powershell
# For HTTP requests
pip install requests

# For data analysis (if needed)
pip install pandas numpy

# For web development (if needed)
pip install flask  # or fastapi, django, etc.

# For code formatting
pip install black

# For linting
pip install flake8
```

### 4c. Save All Dependencies
```powershell
pip freeze > requirements.txt
```

This saves all installed packages and their versions to `requirements.txt`.

---

## Step 5: Create Your Main Code File

Create `src/main.py` (or any name you prefer):

```python
def main():
    print("Hello, Python project!")

if __name__ == "__main__":
    main()
```

**In PowerShell:**
```powershell
@"
def main():
    print("Hello, Python project!")

if __name__ == "__main__":
    main()
"@ | Out-File -FilePath src\main.py -Encoding utf8
```

---

## Step 6: Create Test File

Create `tests/test_main.py`:

```python
from src.main import main

def test_main_output(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello, Python project!" in captured.out
```

**In PowerShell:**
```powershell
@"
from src.main import main

def test_main_output(capsys):
    main()
    captured = capsys.readouterr()
    assert "Hello, Python project!" in captured.out
"@ | Out-File -FilePath tests\test_main.py -Encoding utf8
```

---

## Step 7: Run Your Tests

**In PowerShell (with venv activated):**
```powershell
pytest
```

You should see: `1 passed` if everything works correctly.

---

## Step 8: Run Your Application

**In PowerShell (with venv activated):**
```powershell
# Run as a module
python -m src.main

# Or if you have a script entry point
python src/main.py
```

---

## Step 9: Optional - Initialize Git (Version Control)

**In PowerShell (from project root):**
```powershell
# Initialize git repository
git init

# Create .gitignore file
@"
# Virtual Environment
.venv/
venv/
env/

# Python cache
__pycache__/
*.pyc
*.pyo
*.pyd

# IDE
.vscode/
.idea/
*.swp

# Testing
.pytest_cache/
.coverage
htmlcov/

# Distribution
dist/
build/
*.egg-info/
"@ | Out-File -FilePath .gitignore -Encoding utf8

# Add files and commit
git add .
git commit -m "Initial project setup"
```

---

## Step 10: Create README.md (Documentation)

Create or update `README.md` with project information:

```markdown
# Your Project Name

## Description
Brief description of what your project does.

## Setup

1. Create virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run tests:
   ```powershell
   pytest
   ```

4. Run the application:
   ```powershell
   python -m src.main
   ```

## Project Structure
```
your-project-name/
  ├── src/              # Source code
  ├── tests/            # Test files
  ├── .venv/            # Virtual environment (not in git)
  ├── requirements.txt  # Dependencies
  └── README.md         # This file
```
```

---

## Quick Reference Checklist

When starting a new project, follow this checklist:

- [ ] Create project folder
- [ ] Create `src/` folder
- [ ] Create `tests/` folder
- [ ] Create `src/__init__.py` (empty file)
- [ ] Create `pytest.ini` with `pythonpath = .`
- [ ] Create virtual environment: `python -m venv .venv`
- [ ] Activate virtual environment: `.\venv\Scripts\activate`
- [ ] Install pytest: `pip install pytest`
- [ ] Install other dependencies as needed
- [ ] Save dependencies: `pip freeze > requirements.txt`
- [ ] Create your code files in `src/`
- [ ] Create test files in `tests/`
- [ ] Run tests: `pytest`
- [ ] (Optional) Initialize git: `git init`
- [ ] (Optional) Create `.gitignore`
- [ ] (Optional) Create `README.md`

---

## Common Commands Reference

```powershell
# Activate virtual environment
.\.venv\Scripts\activate

# Deactivate virtual environment
deactivate

# Install a package
pip install package-name

# Install all dependencies from requirements.txt
pip install -r requirements.txt

# Save current dependencies
pip freeze > requirements.txt

# Run tests
pytest

# Run tests with verbose output
pytest -v

# Run specific test file
pytest tests/test_main.py

# Run your application
python -m src.main
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'src'"
- Make sure `src/__init__.py` exists
- Make sure `pytest.ini` exists with `pythonpath = .`
- Make sure you're running commands from the project root

### "pytest: command not found"
- Make sure virtual environment is activated
- Install pytest: `pip install pytest`

### "Import errors"
- Make sure virtual environment is activated
- Make sure all dependencies are installed: `pip install -r requirements.txt`
