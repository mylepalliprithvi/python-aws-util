# python-aws-util

Lightweight Python helper classes that wrap common [boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html) operations for S3, DynamoDB, EC2, Secrets Manager, and SQS.

## Requirements

- Python >= 3.13
- AWS credentials configured (via environment variables, shared config/credentials file, or an assumed role)

## Installation

```bash
uv sync
```

## Usage

Each AWS service has a dedicated util class. Most accept an optional `boto3.Session` so you can control credentials, region, and profile.

### S3Util

```python
from python_aws_util.s3util import S3Util

s3 = S3Util()
s3.list_buckets()
s3.list_objects(bucket_name="my-bucket", prefix="logs/")
s3.upload_object(bucket_name="my-bucket", object_name="file.txt")
s3.download_object(bucket_name="my-bucket", object_name="file.txt", file_path="local/file.txt")
```

### DynamoDBUtil

```python
from python_aws_util.dynamodbutil import DynamoDBUtil

ddb = DynamoDBUtil()
ddb.put_item(table_name="my-table", item={"id": "123", "name": "example"})
ddb.get_item(table_name="my-table", key_name={"id": "123"})
ddb.check_item(table_name="my-table", key_name={"id": "123"})
ddb.delete_item(table_name="my-table", key_name={"id": "123"})
```

### EC2Util

```python
from python_aws_util.ec2util import EC2Util

ec2 = EC2Util()
ec2.list_instances()
ec2.list_load_balancers()
```

### SecretsManagerUtil

```python
from python_aws_util.secretsmanagerutil import SecretsManagerUtil

secrets = SecretsManagerUtil()
secrets.fetch_secret_value(secret_name="my-secret", secret_key="password")
```

### SQSUtil

```python
from python_aws_util.sqsutil import SQSUtil

sqs = SQSUtil()
sqs.get_queue_url(queue_name="my-queue")
sqs.drop_message_into_queue(queue_name="my-queue", message={"key": "value"})
```

## Development

```bash
uv sync
uv run ruff check .
```
