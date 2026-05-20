FROM python:3.11-slim

WORKDIR /app

COPY minesweeper.py .

CMD ["python", "minesweeper.py"]