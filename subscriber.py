import paho.mqtt.client as mqtt
import csv
import os
from datetime import datetime

csv_file = "data_sampah.csv"

# Membuat file CSV jika belum ada
if not os.path.exists(csv_file):
    with open(csv_file, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Waktu", "Topik", "Nilai"])

def on_message(client, userdata, msg):

    topic = msg.topic
    value = msg.payload.decode()
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(topic, value)

    with open(csv_file, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([waktu, topic, value])

client = mqtt.Client()

client.connect("broker.hivemq.com", 1883)

client.subscribe("iot/sampah/#")

client.on_message = on_message

print("Menunggu data MQTT...")

client.loop_forever()