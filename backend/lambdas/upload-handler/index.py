import json
import boto3
import os
import base64
from datetime import datetime

# TODO: Initialize S3 client
# s3 = boto3.client('s3')

def handler(event, context):
    """
    Lambda handler for uploading files to S3.

    Week 1 Learning Goals:
    1. Understand Lambda event structure
    2. Learn boto3 S3 operations
    3. Practice error handling
    4. Use environment variables
    5. Return proper API responses

    TODO: Implement this function to:
    1. Get the bucket name from environment variables
    2. Extract file content from the event (could be base64 encoded)
    3. Generate a unique file key (use timestamp + filename)
    4. Upload to S3 using boto3
    5. Return success/error response

    Expected event format:
    {
        "fileName": "paper.pdf",
        "fileContent": "<base64-encoded-content>",
        "contentType": "application/pdf"
    }
    """

    print(f"Received event: {json.dumps(event)}")

    try:
        # YOUR CODE HERE
        # Step 1: Get bucket name from environment
        # bucket_name = os.environ.get('BUCKET_NAME')

        # Step 2: Parse event
        # file_name = event.get('fileName')
        # file_content = event.get('fileContent')
        # content_type = event.get('contentType', 'application/pdf')

        # Step 3: Decode base64 content if needed
        # file_bytes = base64.b64decode(file_content)

        # Step 4: Generate unique key
        # timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
        # s3_key = f"uploads/{timestamp}-{file_name}"

        # Step 5: Upload to S3
        # s3.put_object(
        #     Bucket=bucket_name,
        #     Key=s3_key,
        #     Body=file_bytes,
        #     ContentType=content_type
        # )

        return {
            'statusCode': 200,
            'body': json.dumps({
                'message': 'File uploaded successfully',
                # 's3Key': s3_key,
                # 'bucket': bucket_name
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
