import boto3
from typing import Any
class DynamoDBUtil:
    def __init__(self):
        self.ddbclient = boto3.resource('dynamodb')

    def check_item(self,table_name : str,key_name :dict[str,Any])->bool:
        return self.get_item(table_name=table_name,key_name=key_name) is not None

    def get_item(self,table_name : str,key_name : dict[str,Any])->dict[str,Any] | None:
        response =  self.ddbclient.Table(table_name).get_item(Key=key_name)
        return response.get('Item')

    def delete_item(self,table_name : str,key_name : dict[str,Any])->bool:
        response = self.ddbclient.Table(table_name).delete_item(Key=key_name,ReturnValues='ALL_OLD')
        return 'Attributes' in response

    def put_item(self,table_name : str,item : dict[str,Any])->None:
        return self.ddbclient.Table(table_name).put_item(Item=item)