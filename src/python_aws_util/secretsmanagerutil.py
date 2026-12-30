import boto3
import json
class SecretsManagerUtil:
    def __init__(self):
        self.secretsmanagerutil = boto3.client('secretsmanager')

    def fetch_secret_value(self,secret_name : str, secret_key : str)->str:
        response = self.secretsmanagerutil.get_secret_value(SecretId=secret_name)
        return json.loads(response['SecretString'])[secret_key]