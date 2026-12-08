FROM python:3.12-slim

WORKDIR /app

ENV PYTHONIOENCODING=utf-8 \
    PYTHONUNBUFFERED=1 \
    WEIGHT=75 \
    HEIGHT=180 \
    AGE=20 \
    SEX=m \
    ACTIVITY=mid \
    GOAL=keep

COPY calories.py .

CMD ["python", "calories.py"]
