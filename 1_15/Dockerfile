FROM python:3.12.16-slim

WORKDIR /app

COPY worldclock.py .

RUN pip install geopy timezonefinder

CMD ["python", "worldclock.py"]
