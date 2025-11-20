import json
import boto3
import os
import base64

# TODO: Initialize S3 client

def handler(event, context):
    """
    Lambda handler for downloading files from S3.

    Week 1 Learning Goals:
    1. Read from S3 using boto3
    2. Handle file not found errors
    3. Return binary data properly

    TODO: Implement this function to:
    1. Get the bucket name from environment variables
    2. Extract the S3 key from the event
    3. Download file from S3
    4. Return file content (base64 encoded for API Gateway)

    Expected event format:
    {
        "s3Key": "uploads/20240101-120000-paper.pdf"
    }
    """

    print(f"Received event: {json.dumps(event)}")

    try:
        # YOUR CODE HERE
        # Step 1: Get bucket name
        # bucket_name = os.environ.get('BUCKET_NAME')

        # Step 2: Get S3 key from event
        # s3_key = event.get('s3Key')

        # Step 3: Download from S3
        # response = s3.get_object(Bucket=bucket_name, Key=s3_key)
        # file_content = response['Body'].read()

        # Step 4: Encode to base64 for API response
        # encoded_content = base64.b64encode(file_content).decode('utf-8')

        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'File downloaded successfully',
                # 'fileContent': encoded_content,
                # 'contentType': response['ContentType']
            })
        }

    except Exception as e:
        print(f"Error: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({
                'error': str(e)
            })
        }
