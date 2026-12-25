# OpenShift CI/CD sample project

This is a **starter repository**, not evidence of a completed assignment. GitHub Actions can run after you push it to your own GitHub account. OpenShift screenshots must be captured from your real lab.

## Files
- `.github/workflows/workflow.yml`: flake8 lint and pytest tests
- `.tekton/tasks.yml`: Tekton cleanup and nose tests
- `app.py`: Flask application on port 8000 with SERVICERUNNING startup log
- `tests/test_app.py`: basic test

## Setup
```bash
python -m pip install -r requirements.txt
python -m pytest -q
python app.py
```

## GitHub upload
Create a new empty GitHub repository, then upload the contents of this folder, including hidden `.github` and `.tekton` directories. Confirm GitHub Actions succeeded before capturing evidence.

## OpenShift
The included Tekton tasks are examples and require an OpenShift cluster, permissions, PVC, and configured pipeline before any genuine successful-run screenshots can be produced. Do not submit illustrative mockups as actual run evidence.
