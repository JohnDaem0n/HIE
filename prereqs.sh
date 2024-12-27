#!/bin/bash

# Check for Node.js and Python installation
echo "Checking prerequisites..."
if ! command -v node &>/dev/null || ! command -v python3 &>/dev/null; then
  echo "Node.js and Python3 are required. Please install them before proceeding."
  exit 1
fi

# Define directories to create
PROJECT_STRUCTURE=(
  "backend/routes"
  "backend/models"
  "backend/services"
  "backend/ml_models"
  "backend/tests"
  "backend"
  "backend/infrastructure"
  "backend/defi_scripts"
  "docs"
  "database/migrations"
  "src/api"
  "src/components"
  "src/lib"
  "src/styles"
  "public"
)

# Merge the folder structure
echo "Merging folder structure..."
for dir in "${PROJECT_STRUCTURE[@]}"; do
  mkdir -p "$dir"
done

# Backend Setup
echo "Setting up Python backend environment..."
cd backend || exit
python3 -m venv venv
source venv/bin/activate

# Backend dependencies
echo "Installing Python dependencies..."
cat <<EOF >requirements.txt
fastapi==0.95.2
uvicorn==0.21.1
pydantic==1.10.2
motor==3.1.1
asyncpg==0.25.0
sqlalchemy==1.4.39
transformers==4.21.3
tensorflow==2.9.1
keras==2.9.1
scikit-learn==1.0.2
textblob==0.17.1
tweepy==4.9.0
python-dotenv==1.0.0
redis==4.3.4
requests==2.31.0
EOF

pip install -r requirements.txt
deactivate

# Docker and Infrastructure Setup
echo "Creating infrastructure files..."
cat <<EOF >infrastructure/Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
EOF

cat <<EOF >infrastructure/docker-compose.yml
version: '3.9'
services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    volumes:
      - .:/app
EOF

# Frontend Setup
cd ../ || exit
echo "Setting up Next.js frontend..."
npm install

# Update Tailwind configuration
cat <<EOF >tailwind.config.ts
import { nextui } from "@nextui-org/react";

/** @type {import('tailwindcss').Config} */
const config = {
  content: [
    "./src/**/*.{js,ts,jsx,tsx}",
    "./pages/**/*.{js,ts,jsx,tsx}",
    "./components/**/*.{js,ts,jsx,tsx}",
    "./node_modules/@nextui-org/react/dist/**/*.{js,ts,jsx,tsx}",
    "./node_modules/@nextui-org/theme/dist/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {},
  },
  darkMode: "class",
  plugins: [nextui()],
};

export default config;
EOF

# Create example backend API route
cat <<EOF >backend/main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Hybrid Investment Ecosystem API!"}
EOF

# Create example ML model script
cat <<EOF >backend/ml_models/sentiment_analysis.py
from transformers import pipeline

def analyze_sentiment(text):
    sentiment_pipeline = pipeline("sentiment-analysis")
    return sentiment_pipeline(text)
EOF

# Final Message
echo "Installation complete! Your project structure is ready."
