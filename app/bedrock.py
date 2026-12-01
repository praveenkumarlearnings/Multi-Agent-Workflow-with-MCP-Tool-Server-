import asyncio
import boto3
from botocore.config import Config
from app.config import REGION, MODEL_ID

class Bedrock:
    def __init__(self):
        self.client = boto3.client('bedrock-runtime', region_name=REGION, config=Config(connect_timeout=10, read_timeout=60, retries={'max_attempts': 2, 'mode': 'standard'}))

    async def generate(self, system: str, prompt: str) -> str:
        result = await asyncio.to_thread(self.client.converse, modelId=MODEL_ID, system=[{'text': system}], messages=[{'role':'user','content':[{'text':prompt}]}], inferenceConfig={'maxTokens':1000,'temperature':0.1})
        return '\n'.join(b['text'] for b in result['output']['message']['content'] if 'text' in b)
