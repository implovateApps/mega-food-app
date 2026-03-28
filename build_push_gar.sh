#!/bin/bash

# 🛑 YAHAN APNA GOOGLE CLOUD PROJECT ID DALEIN
PROJECT_ID="gcp-level-2"
REGION="us-central1"
REPO="mega-food-repo"

# Yeh lamba URL Google ka standard format hai
GAR_URL="$REGION-docker.pkg.dev/$PROJECT_ID/$REPO"

echo "🚀 Starting Master Build & Push to Artifact Registry..."

SERVICES=("frontend" "user" "restaurant" "order" "payment" "delivery" "notification")

for SERVICE in "${SERVICES[@]}"
do
  APP_NAME=$(echo $SERVICE | cut -d'-' -f2)-app
  IMAGE_PATH="$GAR_URL/$APP_NAME:v1"
  
  echo "----------------------------------------"
  echo "📦 Building & Pushing: $APP_NAME"
  echo "----------------------------------------"
  
  cd $SERVICE
  
  # 1. Build the image with GAR Tag
  docker build --platform linux/amd64 -t $IMAGE_PATH .
  
  # 2. Push to Google Artifact Registry
  docker push $IMAGE_PATH
  
  cd ..
done

echo "✅ All 7 Microservices securely pushed to Artifact Registry!"