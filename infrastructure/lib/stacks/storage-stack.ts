import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class StorageStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // TODO: Create an S3 bucket for storing documents
    // Hints:
    // - Use s3.Bucket construct
    // - Enable versioning for safety
    // - Set removal policy for development (DESTROY for dev, RETAIN for prod)
    // - Consider encryption settings

    const documentBucket = new s3.Bucket(this, 'DocumentBucket', {
      // YOUR CODE HERE
      // bucketName: ???
      // versioned: ???
      // encryption: ???
      // removalPolicy: ???
    });

    // TODO: Create a Lambda function for uploading files
    // Hints:
    // - Use lambda.Function construct
    // - Runtime: Python 3.11
    // - Handler: index.handler
    // - Code: lambda.Code.fromAsset('path-to-your-lambda')
    // - Pass bucket name as environment variable

    const uploadHandler = new lambda.Function(this, 'UploadHandler', {
      // YOUR CODE HERE
    });

    // TODO: Grant the Lambda function permission to write to S3
    // Hint: use documentBucket.grantWrite(uploadHandler)

    // TODO: Create a Lambda function for downloading files
    const downloadHandler = new lambda.Function(this, 'DownloadHandler', {
      // YOUR CODE HERE
    });

    // TODO: Grant the Lambda function permission to read from S3

    // TODO: Add CloudFormation outputs so you can see the bucket name and Lambda ARNs
    new cdk.CfnOutput(this, 'BucketName', {
      value: documentBucket.bucketName,
      description: 'S3 bucket for documents',
    });

    // Add more outputs for Lambda functions
  }
}
