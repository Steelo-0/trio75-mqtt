![Python](https://img.shields.io/badge/python-3.11-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-stable-brightgreen)
# TRIO 7.5 → MQTT → Home Assistant

Bridge for ABB / FIMER / Power-One TRIO inverters to MQTT and Home Assistant.

## Features

- RS485 inverter reading via aurorapy
- MQTT publishing
- Simple integration with Home Assistant
- Systemd & Docker support
- Watchdog + auto restart

## Supported devices

- TRIO 7.5-TL-OUTD
- TRIO 8.2 / 8.5 (should work)

## Installation (Python)

```bash
sudo apt install python3-venv -y

mkdir -p /opt/trio75
cd /opt/trio75

python3 -m venv venv
./venv/bin/pip install -r requirements.txt

cp .env.example .env
nano .env

./venv/bin/python trio75_mqtt.py

![kuva](images/image.png)
