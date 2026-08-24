import os
import json
import threading
from kafka import KafkaConsumer
from database import SessionLocal, ApiRequestLog
from ml_model import AnomalyDetector
from datetime import datetime

KAFKA_BROKER = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
TOPIC = "traffic-logs"

detector = AnomalyDetector()

def consume_logs():
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers=[KAFKA_BROKER],
        value_deserializer=lambda x: json.loads(x.decode('utf-8')),
        auto_offset_reset='earliest',
        enable_auto_commit=True,
        group_id='ml-group'
    )

    print(f"Connected to Kafka broker at {KAFKA_BROKER}. Listening to topic: {TOPIC}")

    for message in consumer:
        data = message.value
        
        body_size = data.get("bodySize", 0)
        duration_ms = data.get("durationMs", 0)
        
        score, is_anomaly = detector.predict(body_size, duration_ms)
        
        print(f"Received Log: {data.get('method')} {data.get('uri')} | Score: {score:.4f} | Anomaly: {is_anomaly}")
        
        db = SessionLocal()
        try:
            log_entry = ApiRequestLog(
                method=data.get("method"),
                uri=data.get("uri"),
                ip_address=data.get("ipAddress"),
                body_size=body_size,
                response_status=data.get("responseStatus"),
                duration_ms=duration_ms,
                anomaly_score=float(score),
                is_anomaly=bool(is_anomaly),
                timestamp=datetime.fromtimestamp(data.get("timestamp") / 1000.0)
            )
            db.add(log_entry)
            db.commit()
        except Exception as e:
            print(f"DB Error: {e}")
            db.rollback()
        finally:
            db.close()

def start_consumer():
    thread = threading.Thread(target=consume_logs, daemon=True)
    thread.start()
