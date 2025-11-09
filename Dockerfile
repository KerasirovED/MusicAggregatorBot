FROM python:3.10.4-alpine
WORKDIR /music_aggregator_bot
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "bot.py"]