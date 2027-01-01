import boto3
from pathlib import Path
class S3Util:
    def __init__(self, session : boto3.Session | None = None):
        session = session or boto3.Session()
        self.s3client = session.client('s3')

    def list_buckets(self)->list[dict]:
        paginator = self.s3client.get_paginator('list_buckets')
        return [
            bucket for page in paginator.paginate()
            for bucket in page.get('Buckets',[])
        ]

    def list_objects(self, bucket_name : str,prefix: str = "")->list[dict]:
        paginator = self.s3client.get_paginator('list_objects_v2')
        return [
            object for page in paginator.paginate(Bucket=bucket_name,Prefix=prefix)
            for object in page.get('Contents',[])
        ]

    def upload_object(self,bucket_name: str, object_name: str):
        self.s3client.upload_file(object_name, Bucket=bucket_name, Key=object_name)

    def download_object(self,bucket_name: str, object_name: str,file_path: str):
        target = Path(file_path or Path(object_name).name)
        target.parent.mkdir(parents=True, exist_ok=True)
        self.s3client.download_file(bucket_name, object_name,str(target))