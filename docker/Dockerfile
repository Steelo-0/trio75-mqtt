FROM python:3.11-slim
WORKDIR /app
RUN pip install aurorapy paho-mqtt
COPY trio75_mqtt.py /app/
CMD ["python","/app/trio75_mqtt.py"]
