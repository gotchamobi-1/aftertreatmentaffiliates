.PHONY: dev

# Hot-reloading dev server — this is what the gCode live canvas renders.
dev:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --app-dir backend
