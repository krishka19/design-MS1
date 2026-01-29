from google.cloud import pubsub_v1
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
subscription_id = "labels-csv-topic-sub"

subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path(project_id, subscription_id)

print(f"Listening for messages on {subscription_path}..\n")

def callback(message: pubsub_v1.subscriber.message.Message) -> None:
    record = json.loads(message.data.decode("utf-8"))

    for key, value in record.items():
        print(f"{key}: {value}")
    print()

    message.ack()

with subscriber:
    streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
    try:
        streaming_pull_future.result()
    except KeyboardInterrupt:
        streaming_pull_future.cancel()
