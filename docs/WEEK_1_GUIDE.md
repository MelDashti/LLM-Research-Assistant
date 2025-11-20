# Week 1: S3 + Lambda Basics

## 🎯 Learning Objectives
By the end of Week 1, you will understand:
- How S3 works (buckets, objects, permissions)
- How Lambda functions are invoked and execute
- IAM roles and policies (principle of least privilege)
- CloudWatch Logs for debugging
- Infrastructure as Code with AWS CDK

## 📚 Prerequisites Study (Do This First!)

### 1. Watch These Videos (2-3 hours)
- [AWS S3 Basics](https://www.youtube.com/results?search_query=aws+s3+tutorial+for+beginners) (30 min)
- [AWS Lambda Introduction](https://www.youtube.com/results?search_query=aws+lambda+tutorial) (30 min)
- [AWS IAM Explained](https://www.youtube.com/results?search_query=aws+iam+tutorial) (30 min)
- [AWS CDK Crash Course](https://www.youtube.com/results?search_query=aws+cdk+tutorial) (1 hour)

### 2. Read AWS Documentation
- [S3 Getting Started](https://docs.aws.amazon.com/s3/index.html)
- [Lambda Getting Started](https://docs.aws.amazon.com/lambda/index.html)
- [IAM Best Practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)

## 🛠️ Day-by-Day Tasks

### Day 1: AWS Setup & First S3 Bucket
**Time: 2-3 hours**

1. **Set up AWS Account**
   ```bash
   # Install AWS CLI
   # macOS
   brew install awscli

   # Linux
   curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
   unzip awscliv2.zip
   sudo ./aws/install

   # Configure credentials
   aws configure
   # Enter: Access Key ID, Secret Access Key, Region (us-east-1), Output (json)
   ```

2. **Set Up Billing Alerts**
   - Go to AWS Console → Billing → Budgets
   - Create budget: $50/month
   - Set alerts at 50%, 80%, 100%
   - **DO THIS FIRST!**

3. **Create S3 Bucket Manually (Learn by Clicking)**
   - Go to S3 Console
   - Click "Create Bucket"
   - Note all the options: versioning, encryption, public access
   - Upload a test file
   - Download it back
   - Delete the bucket (you'll recreate with CDK)

4. **Study Questions (Answer These!)**
   - What is a bucket policy vs IAM policy?
   - What does "block public access" mean?
   - What is S3 versioning and why use it?
   - What are S3 storage classes?

### Day 2-3: CDK Setup & Infrastructure Code
**Time: 4-5 hours**

1. **Install CDK and Dependencies**
   ```bash
   cd infrastructure
   npm install
   ```

2. **Bootstrap CDK**
   ```bash
   cdk bootstrap
   # This creates necessary resources in your AWS account
   ```

3. **Complete the StorageStack**
   - Fill in the TODOs in `storage-stack.ts`
   - Create the S3 bucket with:
     - Versioning enabled
     - Server-side encryption (AES256)
     - RemovalPolicy.DESTROY (for dev)
     - Block public access

   **Hint:**
   ```typescript
   const bucket = new s3.Bucket(this, 'DocumentBucket', {
     versioned: true,
     encryption: s3.BucketEncryption.S3_MANAGED,
     removalPolicy: cdk.RemovalPolicy.DESTROY,
     autoDeleteObjects: true,
     blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
   });
   ```

4. **Deploy Your First Stack**
   ```bash
   cdk synth  # See what CloudFormation template will be generated
   cdk deploy # Deploy to AWS
   ```

5. **Verify in AWS Console**
   - Check S3 console for your new bucket
   - Look at CloudFormation stack
   - Check IAM roles that were created

6. **Study Questions**
   - What is CloudFormation and how does CDK use it?
   - What resources were created besides the S3 bucket?
   - Where can you see the IAM roles created?

### Day 4-5: Lambda Functions
**Time: 5-6 hours**

1. **Complete Upload Handler**
   - Fill in TODOs in `backend/lambdas/upload-handler/index.py`
   - Implement file upload logic
   - Add error handling

2. **Update CDK Stack for Upload Lambda**
   - Complete Lambda function definition in `storage-stack.ts`
   - Set environment variable for bucket name
   - Grant S3 write permissions

   **Hint:**
   ```typescript
   const uploadHandler = new lambda.Function(this, 'UploadHandler', {
     runtime: lambda.Runtime.PYTHON_3_11,
     handler: 'index.handler',
     code: lambda.Code.fromAsset('../backend/lambdas/upload-handler'),
     environment: {
       BUCKET_NAME: documentBucket.bucketName,
     },
     timeout: cdk.Duration.seconds(30),
   });

   documentBucket.grantWrite(uploadHandler);
   ```

3. **Deploy and Test Upload**
   ```bash
   cdk deploy

   # Test Lambda from CLI
   aws lambda invoke \
     --function-name <your-upload-function-name> \
     --payload '{"fileName":"test.txt","fileContent":"SGVsbG8gV29ybGQ=","contentType":"text/plain"}' \
     response.json

   # Check the response
   cat response.json

   # Verify file in S3
   aws s3 ls s3://<your-bucket-name>/uploads/
   ```

4. **Complete Download Handler**
   - Fill in TODOs in `backend/lambdas/download-handler/index.py`
   - Implement download logic
   - Handle file not found errors

5. **Update CDK for Download Lambda**
   - Similar to upload handler
   - Grant S3 read permissions

6. **Deploy and Test Download**
   ```bash
   cdk deploy

   # Test download
   aws lambda invoke \
     --function-name <your-download-function-name> \
     --payload '{"s3Key":"uploads/your-test-file.txt"}' \
     download-response.json
   ```

7. **Debug with CloudWatch**
   ```bash
   # Tail logs in real-time
   aws logs tail /aws/lambda/<function-name> --follow

   # Or use AWS Console → CloudWatch → Log Groups
   ```

### Day 6-7: IAM Deep Dive & Cleanup
**Time: 3-4 hours**

1. **Study IAM Roles Created**
   - Go to IAM Console → Roles
   - Find roles created by CDK (will have stack name in them)
   - Look at attached policies
   - Understand trust relationships

2. **Experiment with Permissions**
   - Try removing S3 permissions from Lambda role
   - Invoke Lambda and watch it fail
   - Check CloudWatch logs for permission errors
   - Add permissions back

   **This is important!** Breaking things teaches you how IAM works.

3. **Add Custom IAM Policy (Optional Challenge)**
   - Modify your Lambda to only access specific S3 prefixes
   - Example: Only allow uploads to `uploads/` folder

   **Hint:**
   ```typescript
   uploadHandler.addToRolePolicy(new iam.PolicyStatement({
     actions: ['s3:PutObject'],
     resources: [documentBucket.arnForObjects('uploads/*')],
   }));
   ```

4. **Cost Review**
   - Check AWS Cost Explorer
   - See what you've spent (should be < $1)
   - Understand S3 pricing (storage + requests)
   - Understand Lambda pricing (invocations + duration)

5. **Cleanup (Optional)**
   ```bash
   # Destroy the stack if you want
   cdk destroy

   # This will delete everything
   # Good practice: destroy when not using to avoid costs
   ```

## ✅ Week 1 Success Criteria

You've completed Week 1 when you can:
- [ ] Deploy infrastructure using CDK
- [ ] Upload a file to S3 via Lambda
- [ ] Download a file from S3 via Lambda
- [ ] Read CloudWatch logs to debug issues
- [ ] Explain IAM roles vs policies
- [ ] Understand S3 bucket permissions
- [ ] Know how to check AWS costs

## 🐛 Common Issues & Solutions

### Issue: CDK Bootstrap Fails
```
Error: This stack uses assets, so the toolkit stack must be deployed
```
**Solution:** Run `cdk bootstrap` first

### Issue: Lambda Can't Access S3
```
AccessDenied: Access Denied
```
**Solution:** Check IAM role has S3 permissions. Use `documentBucket.grantWrite()` in CDK.

### Issue: Lambda Timeout
```
Task timed out after 3.00 seconds
```
**Solution:** Increase timeout in Lambda definition:
```typescript
timeout: cdk.Duration.seconds(30)
```

### Issue: Can't Find Logs
**Solution:**
```bash
# List all log groups
aws logs describe-log-groups --query 'logGroups[*].logGroupName'

# Find your Lambda logs
aws logs describe-log-groups | grep <function-name>
```

## 📝 Learning Checkpoints

### Checkpoint 1: S3 Understanding
Can you explain:
- What's the difference between a bucket and an object?
- How does S3 versioning work?
- What happens if two uploads have the same key?
- What are S3 storage classes and when to use them?

### Checkpoint 2: Lambda Understanding
Can you explain:
- How is a Lambda function triggered?
- What is the Lambda execution environment?
- What are cold starts?
- How does Lambda scale?

### Checkpoint 3: IAM Understanding
Can you explain:
- What's a resource-based policy vs identity-based policy?
- What is the principle of least privilege?
- How do Lambda execution roles work?
- What's the difference between a role and a user?

### Checkpoint 4: CDK Understanding
Can you explain:
- What is CloudFormation and how does CDK use it?
- What happens when you run `cdk deploy`?
- What is a CDK construct?
- How do you pass data between constructs?

## 🎓 Bonus Challenges

If you finish early, try these:

1. **Add S3 Event Trigger**
   - Make Lambda trigger automatically when file is uploaded
   - Use S3 event notifications

2. **Add Tags**
   - Tag all resources with project name and owner
   - Learn about resource tagging best practices

3. **Add S3 Lifecycle Policy**
   - Automatically delete files older than 30 days
   - Or move to cheaper storage class

4. **Create a Test Script**
   - Write a Python script to test your Lambdas
   - Use boto3 to invoke them programmatically

5. **Add Lambda Layers**
   - Create a layer for shared dependencies
   - Reduce deployment package size

## 📚 Resources

### AWS Documentation
- [S3 User Guide](https://docs.aws.amazon.com/s3/index.html)
- [Lambda Developer Guide](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)
- [IAM User Guide](https://docs.aws.amazon.com/iam/index.html)
- [CDK Developer Guide](https://docs.aws.amazon.com/cdk/v2/guide/home.html)

### Tutorials
- [AWS CDK Workshop](https://cdkworkshop.com/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

### Communities
- [r/aws Reddit](https://reddit.com/r/aws)
- [AWS Discord](https://discord.gg/aws)
- [Stack Overflow - AWS Tag](https://stackoverflow.com/questions/tagged/amazon-web-services)

## 🤝 Pair Programming Suggestions

If working with your colleague:

**Session 1: Setup Together**
- Both set up AWS accounts
- Help each other with CDK installation
- Deploy the same stack independently

**Session 2: Divide & Conquer**
- Person A: Implement upload handler
- Person B: Implement download handler
- Teach each other afterward

**Session 3: Code Review**
- Review each other's code
- Try to break each other's Lambda functions
- Discuss IAM improvements

## 📅 Next Week Preview

Week 2 will cover:
- **API Gateway**: Expose your Lambdas as REST APIs
- **Testing**: Local Lambda testing with SAM
- **Error Handling**: Proper error responses and retries
- **CORS**: Frontend integration basics

Get excited! 🚀
