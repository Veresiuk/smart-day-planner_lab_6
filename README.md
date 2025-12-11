# Smart Day Planner

## Опис
FastAPI сервіс, який будує денний план на основі погоди. Використано шаблони Strategy та Observer. MongoDB зберігає плани та налаштування.

## Запуск
1. Встановити Docker & Docker Compose.
2. Відредагувати `docker-compose.yaml` (OPENWEATHER_API_KEY).
3. Запустити:
   ```bash
   docker-compose up --build
