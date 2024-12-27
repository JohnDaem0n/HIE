# Architecture Overview

The Hybrid Investment Ecosystem combines a robust backend (FastAPI) with a modern frontend (Next.js) to enable investment management, predictive analytics, and social sentiment monitoring.

📂 Hybrid Investment Ecosystem
├── 📂 frontend/
│ ├── 📂 app/
│ │ ├── 📄 page.tsx # Main dashboard UI
│ │ └── 📂 api/ # Route handlers for API calls
│ │ ├── 📄 bots/route.ts # Manage bots (3Commas integration)
│ │ ├── 📄 sentiment/route.ts # Sentiment analysis API
│ │ └── 📄 ml/route.ts # ML predictions route
│ ├── 📂 components/ # Reusable UI components
│ ├── 📂 lib/ # Utility functions for API interactions
│ ├── 📂 public/ # Static assets
│ ├── 📂 styles/ # Tailwind CSS styles
│ └── 📄 next.config.js # Next.js configuration
├── 📂 backend/
│ ├── 📄 main.py # FastAPI entry point
│ ├── 📂 routes/ # API routes for various functions
│ │ ├── 📄 sentiment.py # Fetch sentiment analysis
│ │ ├── 📄 trade.py # Trade execution API
│ │ └── 📄 rebalance.py # Portfolio rebalancing logic
│ ├── 📂 models/ # Database models for PostgreSQL
│ ├── 📂 services/ # Integration with external APIs
│ │ ├── 📄 coinbaseadv_service.py # Coinbase Advanced Trade integration
│ │ ├── 📄 3commas_service.py # 3Commas bot integration
│ │ ├── 📄 defi_service.py # DeFi protocols integration
│ │ └── 📄 twitter_service.py # Twitter API integration
│ ├── 📂 ml_models/ # Machine learning models
│ │ ├── 📄 multi_asset_predictor.py # Multi-asset predictive model
│ │ ├── 📄 rl_portfolio_optimizer.py # Reinforcement learning optimizer
│ │ └── 📄 sentiment_analysis.py # Sentiment analysis with transformers
│ ├── 📄 requirements.txt # Python dependencies
│ └── 📂 tests/ # Test cases for backend routes and services
├── 📂 infrastructure/
│ ├── 📄 Dockerfile # Backend Dockerfile
│ ├── 📄 docker-compose.yml # Multi-service deployment
│ ├── 📄 CI_CD.yml # CI/CD pipeline configuration
│ ├── 📄 prometheus.yml # Prometheus configuration
│ └── 📄 grafana_dashboard.json # Grafana dashboard configuration
├── 📂 defi_scripts/
│ ├── 📄 liquid_staking.py # Automated ETH staking via Lido
│ ├── 📄 yield_farming.py # Yield farming scripts (Aave, etc.)
│ └── 📄 defi_monitoring.py # Track DeFi positions using DeBank
├── 📂 docs/
│ ├── 📄 architecture.md # System architecture overview
│ ├── 📄 api_reference.md # API documentation
│ ├── 📄 setup_guide.md # Setup and deployment instructions
│ └── 📄 troubleshooting.md # Common issues and solutions
├── 📂 database/
│ ├── 📄 schema.sql # Database schema for PostgreSQL
│ └── 📂 migrations/ # Database migration scripts
├── 📄 001_create_tables.sql # Create tables for portfolio, trades
├── 📄 002_add_sentiment_table.sql # Table for storing sentiment analysis data
├── 📂 monitoring/
│ ├── 📄 slack_alerts.py # Real-time alerts via Slack
│ ├── 📄 webhook_config.json # Webhook configurations for Slack/Twilio
│ └── 📄 alerts_scheduler.py # Schedule-based monitoring alerts
├── 📄 .env # Environment variables
├── 📄 .gitignore # Ignore sensitive and unnecessary files
├── 📄 README.md # Project documentation
└── 📄 LICENSE # License file
