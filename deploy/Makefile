.PHONY: up down logs seed superset-admin

up:
	docker compose -f deploy/docker-compose.yml --project-directory . up -d --build

down:
	docker compose -f deploy/docker-compose.yml --project-directory . down -v

logs:
	docker compose -f deploy/docker-compose.yml --project-directory . logs -f --tail=100

seed:
	curl -s -X POST http://localhost:8080/ingest/survey \
	  -H "Content-Type: application/json" \
	  --data-binary @deploy/seeds/fact_surveys.json | jq .

superset-admin:
	docker exec -it $$(docker ps --filter ancestor=apache/superset:latest -q | head -n1) \
	  superset fab create-admin --username admin --firstname Admin --lastname User --email admin@example.com --password admin
	docker exec -it $$(docker ps --filter ancestor=apache/superset:latest -q | head -n1) superset init
