import boto3

class EC2Util:
    def __init__(self, session: boto3.Session | None = None):
        session = session or boto3.Session()
        self.ec2 = boto3.client('ec2')
        self.elbv2 = session.client('elbv2')

    def list_instances(self)->list[dict]:
        paginator = self.ec2.get_paginator('describe_instances')
        return [
            instance for page in paginator.paginate()
            for reservation in page['Reservations']
            for instance in reservation['Instances']
        ]

    def list_load_balancers(self)->list[dict]:
        paginator = self.elbv2.get_paginator('describe_load_balancers')
        return [
            lb for page in paginator.paginate()
            for reservation in page['Reservations']
            for lb in reservation['LoadBalancers']
        ]