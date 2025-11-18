# InsightED — Open Analytics Platform for Schools & Municipalities

**InsightED** is a privacy‑safe, open‑source platform that ingests education data (surveys, outcomes), enriches it with AI, and serves analytics to schools, municipalities, and foundations. This repository contains a **ready‑to‑run local stack** (Postgres, MinIO, Ingestion API, ML API, Superset) so you can develop features and demo end‑to‑end quickly.

## ✨ Key Capabilities (v1)
- **Data Ingestion (API/CSV)** with schema constraints and idempotent upserts
- **Warehouse schema (star‑ish)**: `dim_school`, `fact_surveys`, `ml_segments`, `ml_ewi`
- **ML services** for simple segmentation and an early‑warning index (EWI)
- **BI layer** with Apache Superset (dashboards, roles, export)
- **Dev UX**: Docker Compose, Makefile targets, seed data

> This repo is designed for your **NestJS + Python** workflow today, and can cleanly scale to **AWS (ECS/RDS/S3)** later.

---

## 🧱 Architecture (local dev)

```
Postgres 16  ─┬─ Ingestion API (Node/NestJS)
               ├─ ML API (Python/FastAPI)
               ├─ MinIO (S3‑compatible object storage)
               └─ Superset (dashboards)
```

- **Ingestion API**: `POST /ingest/survey` → upserts into `fact_surveys`
- **ML API**: `POST /ml/run` → computes segments + EWI → stores in `ml_*`
- **Superset**: connect to Postgres; build dashboards over facts & dims

---

## 🚀 Quick Start

1) **Clone & configure env**
```bash
cp deploy/.env.example deploy/.env
```

2) **Start the stack**
```bash
make -C deploy up
# or: docker compose -f deploy/docker-compose.yml --project-directory . up -d --build
```

3) **Check services**
- Postgres: `localhost:5432`
- MinIO Console: `http://localhost:9001` (admin / admin123)
- Ingestion API: `http://localhost:8080`
- ML API: `http://localhost:8000`
- Superset: `http://localhost:8088`

4) **Create Superset admin (first time)**
```bash
make -C deploy superset-admin
```

5) **Load seed survey data**
```bash
make -C deploy seed
# Alternatively:
# curl -s -X POST http://localhost:8080/ingest/survey #   -H "Content-Type: application/json" #   --data-binary @deploy/seeds/fact_surveys.json | jq .
```

6) **Run ML pipeline**
```bash
curl -X POST http://localhost:8000/ml/run
```

---

## 📊 Data Model (minimal)

**Dimensions**
- `dim_school(school_id, name, isced_level, municipality_id, region, urbanicity, size_band, tags[])`

**Facts**
- `fact_surveys(school_id, date, respondent_type, topic, score, n)`

**ML**
- `ml_segments(school_id, snapshot_ts, segment_label, confidence)`
- `ml_ewi(school_id, snapshot_ts, ewi_score, reasons)`

> Initial seed data is loaded via `deploy/initdb/01_schema.sql`. You can add more demo data using the ingestion API or direct SQL inserts.

---

## 🔌 API Reference (MVP)

### Ingestion
```
POST /ingest/survey
Content-Type: application/json
[
  {"school_id":"SCH-001","date":"2025-06-01","respondent_type":"teacher","topic":"teacher_support","score":4.1,"n":28}
]
→ 200 {"inserted": 1}
```

### ML
```
POST /ml/run
→ 200 {"segments": <int>, "ewi": <int>}
```

---

## 🧠 ML Notes
The included ML service demonstrates:
- **Segmentation**: simple k‑means on survey averages (extensible to richer features)
- **EWI**: heuristic early‑warning score; replace with your rules or model

All artifacts are persisted back into Postgres for BI consumption.

---

## 🔐 Security & Privacy
- PII‑free by design (works on aggregates)
- Prepared for Row‑Level Security (municipality scoping)
- JWT & audit logging can be added to the NestJS service as you integrate auth

---

## 📦 Project Structure
```
insighted/
├─ deploy/                 # docker-compose, env, seeds, initdb SQL, Makefile
├─ ingestion/              # Node/NestJS (Express platform)
├─ ml/                     # Python FastAPI (ML pipelines)
├─ warehouse/              # dbt placeholder + models (optional for later)
└─ README.md
```

---

## 🛣️ Roadmap
- ✅ MVP: ingestion → ML → BI (this repo)
- 🔜 Add dbt & Great Expectations to CI
- 🔜 RLS & authN/Z (Keycloak or Cognito) + API gateway
- 🔜 React dashboard + Superset embedded charts
- 🔜 Terraform for AWS (RDS, ECS, S3, CloudFront, WAF)

---

## 🧾 License
Apache-2.0 — intended for open collaboration and foundation ownership models.
