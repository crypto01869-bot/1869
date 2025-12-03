uvicorn backend.api.prediction_api:app --reload --port 8000
# then
curl -sS http://127.0.0.1:8000/predict | jq

chmod +x .git/hooks/commit-msg
pip install pre-commit
pre-commit install
