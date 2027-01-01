import boto3
from typing import Any
import json
class SQSUtil:
    def __init__(self):
        self.sqsutil = boto3.client('sqs')

    def drop_message_into_queue(self,queue_name : str, message : dict[str,Any]):
        queue_url = self.get_queue_url(queue_name=queue_name)
        self.sqsutil.send_message(QueueUrl=queue_url, MessageBody=json.dumps(message))

    def get_queue_url(self,queue_name : str) -> str:
        return self.sqsutil.get_queue_url(QueueName=queue_name)