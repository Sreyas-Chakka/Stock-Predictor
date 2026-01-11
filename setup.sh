#!/bin/bash

echo "🚀 Setting up Stock Predictor..."

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+"
    exit 1
fi

if ! command -v python3 &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.10+"
    exit 1
fi

if ! command -v psql &> /dev/null; then
    echo "⚠️  PostgreSQL client not found. Make sure PostgreSQL is installed."
fi

echo "✅ Prerequisites check passed"

# Copy environment file
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit .env with your API keys and configuration"
fi

# Install Node dependencies
echo "📦 Installing Node.js dependencies..."
npm install

cd apps/web
npm install
cd ../..

# Setup Python virtual environment
echo "🐍 Setting up Python environment..."
cd services/ml
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ../..

# Start database
echo "🐘 Starting PostgreSQL with Docker..."
docker-compose up -d postgres

# Wait for database to be ready
echo "Waiting for database to be ready..."
sleep 5

# Run Prisma migrations
echo "📊 Setting up database schema..."
cd apps/web
npx prisma generate
npx prisma db push
cd ../..

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys:"
echo "   - Clerk keys (get from clerk.com)"
echo "   - Market data API key (Alpha Vantage, Polygon, or Finnhub)"
echo ""
echo "2. Start the development servers:"
echo "   npm run dev"
echo ""
echo "3. Access the application:"
echo "   Frontend: http://localhost:3000"
echo "   ML API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
