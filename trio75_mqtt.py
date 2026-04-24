#!/usr/bin/env python3
import json
import time
import logging
import socket
import os
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from aurorapy.client import AuroraSerialClient, AuroraError

MQTT_HOST = os.getenv("MQTT_HOST", "127.0.0.1")
MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))
MQTT_USER = os.getenv("MQTT_USER")
MQTT_PASS = os.getenv("MQTT_PASS")

SERIAL_PORT = os.getenv("SERIAL_PORT", "/dev/ttyUSB0")
ADDRESS = int(os.getenv("ADDRESS", "2"))

BASE_TOPIC = "solar/trio75"

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("trio75")


def mqtt_connect():
    while True:
        try:
            c = mqtt.Client()
            if MQTT_USER:
                c.username_pw_set(MQTT_USER, MQTT_PASS)
            c.connect(MQTT_HOST, MQTT_PORT, 60)
            c.loop_start()
            return c
        except Exception as e:
            log.warning(f"MQTT fail: {e}")
            time.sleep(5)


mqtt_client = mqtt_connect()


def pub(t, p):
    if isinstance(p, dict):
        p = json.dumps(p)
    mqtt_client.publish(f"{BASE_TOPIC}/{t}", p, retain=True)


def now():
    return datetime.now(timezone.utc).isoformat()


def safe(fn):
    try:
        return fn()
    except:
        return None


def main():
    pub("availability", "online")
    last_ok = time.time()

    while True:
        try:
            client = AuroraSerialClient(port=SERIAL_PORT, address=ADDRESS)
            client.connect()

            data = {
                "timestamp": now(),
                "power_w": safe(lambda: client.measure(3)),
                "grid_freq_hz": safe(lambda: client.measure(4)),
                "temp_inverter_c": safe(lambda: client.measure(21)),
                "pv1_v": safe(lambda: client.measure(23)),
                "pv1_a": safe(lambda: client.measure(25)),
                "pv2_v": safe(lambda: client.measure(26)),
                "pv2_a": safe(lambda: client.measure(27)),
                "state_alarm": safe(lambda: client.state(5)),
            }

            pub("state", data)
            pub("power_w", data["power_w"])

            last_ok = time.time()

            log.info(f"OK {data['power_w']}W")

            time.sleep(15)

        except Exception as e:
            log.warning(e)
            pub("availability", "offline")
            time.sleep(10)

        if time.time() - last_ok > 120:
            raise Exception("Watchdog")


if __name__ == "__main__":
    main()
