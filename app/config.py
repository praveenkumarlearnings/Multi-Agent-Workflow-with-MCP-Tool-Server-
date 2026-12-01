import os
from dotenv import load_dotenv
load_dotenv()
REGION = os.getenv('AWS_REGION', 'us-east-1')
MODEL_ID = os.getenv('BEDROCK_MODEL_ID', 'amazon.nova-lite-v1:0')
LOG_ENABLED = os.getenv('CLOUDWATCH_ENABLED', 'false').lower() == 'true'
LOG_GROUP = os.getenv('CLOUDWATCH_LOG_GROUP', '/demo/multi-agent-workflow')
LOG_STREAM = os.getenv('CLOUDWATCH_LOG_STREAM', 'local')
MAX_ATTEMPTS = max(1, min(5, int(os.getenv('MAX_ATTEMPTS', '3'))))
