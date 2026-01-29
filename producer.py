from google.cloud import pubsub_v1
import csv
import glob
import json
import os

# Set GOOGLE_APPLICATION_CREDENTIALS using the JSON key in the current directory
files = glob.glob("*.json")
if not files:
    raise FileNotFoundError("No .json key file found in the current directory.")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = files[0]

# Set these to your actual values
project_id = "tough-timing-485518-u3"
topic_name = "labels-csv-topic"
csv_file = "Labels.csv"

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(project_id, topic_name)

print(f"Publishing messages to {topic_path}")

with open(csv_file, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        message_bytes = json.dumps(row).encode("utf-8")
        future = publisher.publish(topic_path, message_bytes)
        future.result()

print("Producer finished publishing all CSV records.")
