#!/usr/bin/env bash
set -euo pipefail
PROJECT_ID=${GCP_PROJECT_ID:-$(gcloud config get-value project)}
SERVICE=sb-sensex-run
REGION=asia-south1

gcloud builds submit --tag gcr.io/$PROJECT_ID/$SERVICE .
gcloud run deploy $SERVICE \
  --image gcr.io/$PROJECT_ID/$SERVICE \
  --region $REGION \
  --platform managed \
  --allow-unauthenticated
