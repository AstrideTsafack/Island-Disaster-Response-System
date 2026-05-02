.PHONY: up down build test clean
up:    ; docker compose up -d --build
down:  ; docker compose down -v
build: ; docker compose build
test:  ; ./tests/scripts/run-all.sh
logs:  ; docker compose logs -f
clean: ; docker system prune -f
stop: ; docker compose stop