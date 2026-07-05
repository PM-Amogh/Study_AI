#!/bin/bash
cd "$(dirname "$0")/.."

echo "Setting up Local AI Study Assistant..."

echo "Installing backend dependencies..."
cd backend
pip install -r requirements.txt

echo "Creating data directories..."
mkdir -p data/uploads data/vector_db data/sessions data/models

echo "Copying .env.example to .env..."
cp .env.example .env

echo "Installing frontend dependencies..."
cd ../frontend
npm install

echo "Setup complete!"
echo "Run 'python backend/main.py' to start the backend"
echo "Run 'npm run dev' to start the frontend"