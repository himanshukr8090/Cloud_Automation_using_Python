# cloud_automation.py
import boto3
from botocore.exceptions import NoCredentialsError, ClientError

# -------------------------
# Configure AWS session
# -------------------------
aws_region = "us-east-1"  # Change your region
session = boto3.Session(region_name=aws_region)

# S3 client
s3 = session.client('s3')
# EC2 client
ec2 = session.client('ec2')

# -------------------------
# 1️⃣ Create an S3 Bucket
# -------------------------
bucket_name = "my-automation-bucket-12345"  # Must be globally unique
try:
    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={'LocationConstraint': aws_region}
    )
    print(f"S3 Bucket '{bucket_name}' created successfully!")
except ClientError as e:
    print(f"Error creating bucket: {e}")

# -------------------------
# 2️⃣ Launch an EC2 Instance
# -------------------------
try:
    instances = ec2.run_instances(
        ImageId='ami-0c94855ba95c71c99',  # Example Amazon Linux 2 AMI
        MinCount=1,
        MaxCount=1,
        InstanceType='t2.micro',
        KeyName='my-key-pair'  # Replace with your existing key pair
    )
    instance_id = instances['Instances'][0]['InstanceId']
    print(f"EC2 Instance launched: {instance_id}")
except ClientError as e:
    print(f"Error launching EC2: {e}")

# -------------------------
# 3️⃣ List all S3 Buckets
# -------------------------
try:
    response = s3.list_buckets()
    print("Existing S3 Buckets:")
    for bucket in response['Buckets']:
        print(f" - {bucket['Name']}")
except NoCredentialsError:
    print("Credentials not available.")


