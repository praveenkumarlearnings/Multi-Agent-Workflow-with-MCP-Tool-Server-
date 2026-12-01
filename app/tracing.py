import asyncio
import json
import logging
import time
from app.config import LOG_ENABLED, LOG_GROUP, LOG_STREAM, REGION

logger = logging.getLogger('agent_trace')
logger.setLevel(logging.INFO)
if not logger.handlers:
    logger.addHandler(logging.StreamHandler())
logger.propagate = False

class Trace:
    def __init__(self, trace_id):
        self.trace_id = trace_id
        self.events = []

    async def run(self, step, operation):
        start = time.perf_counter()
        status = 'ok'
        try:
            return await operation()
        except Exception:
            status = 'error'
            raise
        finally:
            event = {'trace_id': self.trace_id, 'step': step, 'status': status, 'latency_ms': round((time.perf_counter()-start)*1000, 2), 'timestamp_ms': int(time.time()*1000)}
            self.events.append(event)
            logger.info(json.dumps(event))

    async def flush(self):
        if not LOG_ENABLED or not self.events:
            return False
        def send():
            import boto3
            from botocore.config import Config
            client = boto3.client('logs', region_name=REGION, config=Config(connect_timeout=5, read_timeout=10, retries={'max_attempts': 1}))
            try:
                client.create_log_stream(logGroupName=LOG_GROUP, logStreamName=LOG_STREAM)
            except client.exceptions.ResourceAlreadyExistsException:
                pass
            client.put_log_events(logGroupName=LOG_GROUP, logStreamName=LOG_STREAM, logEvents=[{'timestamp': e['timestamp_ms'], 'message': json.dumps(e)} for e in sorted(self.events, key=lambda e:e['timestamp_ms'])])
        try:
            await asyncio.to_thread(send)
            return True
        except Exception as exc:
            logger.warning('CloudWatch delivery failed for %s: %s', self.trace_id, type(exc).__name__)
            return False
