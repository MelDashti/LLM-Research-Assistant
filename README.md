# LLM Research Assistant

A serverless application for processing academic papers using AWS services.

## Week 1 Goals
- [ ] Set up AWS account and configure CLI
- [ ] Deploy your first S3 bucket using CDK
- [ ] Create a Lambda function to upload files to S3
- [ ] Create a Lambda function to download files from S3
- [ ] Learn IAM roles and permissions
- [ ] View logs in CloudWatch

## Prerequisites
- Node.js 18+ (for CDK)
- Python 3.11+
- AWS Account
- AWS CLI configured

## Setup

1. Install AWS CDK:
```bash
npm install -g aws-cdk
```

2. Configure AWS credentials:
```bash
aws configure
```

3. Install infrastructure dependencies:
```bash
cd infrastructure
npm install
```

4. Bootstrap CDK (first time only):
```bash
cdk bootstrap
```

5. Deploy the storage stack:
```bash
cdk deploy StorageStack
```

## Week 1 Tasks
See `docs/WEEK_1_GUIDE.md` for detailed instructions.

## Useful Commands
- `cdk ls` - List all stacks
- `cdk synth` - Show CloudFormation template
- `cdk deploy` - Deploy stack
- `cdk destroy` - Delete stack
- `aws s3 ls` - List S3 buckets
- `aws logs tail /aws/lambda/<function-name> --follow` - Watch Lambda logs
