# Architecture Overview

The Hybrid Investment Ecosystem combines a robust backend (FastAPI) with a modern frontend (Next.js) to enable investment management, predictive analytics, and social sentiment monitoring.

📂 Hybrid Investment Ecosystem
├── 📂 frontend/
│ ├── 📂 app/
│ │ ├── 📄 page.tsx
│ │ └── 📂 api/
│ │ ├── 📄 bots/route.ts
│ │ ├── 📄 sentiment/route.ts
│ │ └── 📄 ml/route.ts
│ ├── 📂 components/
│ ├── 📂 lib/
│ ├── 📂 public/
│ ├── 📂 styles/
│ └── 📄 next.config.js
├── 📂 backend/
│ ├── 📄 main.py
│ ├── 📂 routes/
│ │ ├── 📄 sentiment.py
│ │ ├── 📄 trade.py
│ │ └── 📄 rebalance.py
│ ├── 📂 models/
│ ├── 📂 services/
│ │ ├── 📄 coinbaseadv_service.py
│ │ ├── 📄 3commas_service.py
│ │ ├── 📄 reddit_service.py
│ │ └── 📄 twitter_service.py
│ ├── 📂 ml_models/
│ │ ├── 📄 predictive_model.py
│ │ ├── 📄 train_model.py
│ │ └── 📄 data_preprocessing.py
│ ├── 📂 tests/
│ ├── 📂 infrastructure/
│ │ ├── 📄 Dockerfile
│ │ ├── 📄 docker-compose.yml
│ │ ├── 📄 prometheus.yml
│ │ └── 📄 grafana_dashboard.json
│ ├── 📂 defi_scripts/
│ │ ├── 📄 liquid_staking.py
│ │ ├── 📄 yield_farming.py
│ │ └── 📄 defi_monitoring.py
│ ├── 📄 requirements.txt
├── 📂 database/
│ ├── 📄 schema.sql
│ └── 📂 migrations/
│ ├── 📄 001_create_tables.sql
├── 📂 docs/
│ ├── 📄 architecture.md
│ ├── 📄 api_reference.md
│ ├── 📄 setup_guide.md
│ └── 📄 troubleshooting.md
├── 📂 public/
├── 📂 styles/
│ ├── 📄 globals.css
├── 📄 tailwind.config.ts
├── 📄 package.json
├── 📄 README.md
