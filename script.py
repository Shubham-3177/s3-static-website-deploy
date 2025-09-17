
import boto3
import os
import mimetypes
from botocore.exceptions import ClientError
import json

def create_bucket(bucket_name, region):
    s3 = boto3.client('s3', region_name=region)
    try:
        print(f"Creating bucket: {bucket_name}")
        # Special case for us-east-1
        if region == 'us-east-1':
            s3.create_bucket(Bucket=bucket_name)
        else:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={'LocationConstraint': region}
            )
        print("Bucket created successfully.")
    except ClientError as e:
        print(f"Bucket creation error: {e}")

def enable_website(bucket_name):
    s3 = boto3.client('s3')
    website_config = {
        'ErrorDocument': {'Key': 'error.html'},
        'IndexDocument': {'Suffix': 'index.html'}
    }
    s3.put_bucket_website(Bucket=bucket_name, WebsiteConfiguration=website_config)
    print("Static website hosting enabled.")

def set_bucket_policy(bucket_name):
    s3 = boto3.client('s3')
    policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Sid": "PublicRead",
            "Effect": "Allow",
            "Principal": "*",
            "Action": ["s3:GetObject"],
            "Resource": [f"arn:aws:s3:::{bucket_name}/*"]
        }]
    }
    s3.put_bucket_policy(Bucket=bucket_name, Policy=json.dumps(policy))
    print("Bucket policy set to public-read.")

def upload_files(folder_path, bucket_name):
    s3 = boto3.client('s3')
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            full_path = os.path.join(root, file)
            relative_path = os.path.relpath(full_path, folder_path)
            content_type, _ = mimetypes.guess_type(full_path)

            print(f"Uploading {relative_path}...")
            s3.upload_file(
                Filename=full_path,
                Bucket=bucket_name,
                Key=relative_path,
                ExtraArgs={'ContentType': content_type or 'binary/octet-stream'}
            )
    print("All files uploaded successfully.")

def main():
    folder_path = './'  # Current folder
    bucket_name = input("Enter your unique S3 bucket name: ")
    region = 'us-east-1'  # You can change the region if needed

    create_bucket(bucket_name, region)
    enable_website(bucket_name)
    set_bucket_policy(bucket_name)
    upload_files(folder_path, bucket_name)

    print(f"\nWebsite deployed successfully!")
    print(f"URL: http://{bucket_name}.s3-website-{region}.amazonaws.com")

if __name__ == "__main__":
    main()
