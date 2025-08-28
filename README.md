# Event-Driven Workflow with AWS S3, Lambda & SNS

This project demonstrates a serverless architecture where:
- Files uploaded to an S3 bucket trigger a Lambda function.
- Lambda processes the file metadata and publishes notifications via SNS.

## Steps

1. **Deploy using AWS SAM**
```bash
sam build
sam deploy --guided
```

2. **Upload file to S3**
```bash
aws s3 cp test.txt s3://<your-bucket-name>/
```

3. **Receive SNS Notification**
- The Lambda function sends a notification with the uploaded file details.

## Folder Structure
- `lambda/` – Lambda function code
- `infra/` – AWS SAM template for deploying S3, Lambda, and SNS
# aws-serverless-s3-lambda-sns
