import json
import boto3
import os

sns_client = boto3.client('sns')
SNS_TOPIC_ARN = os.environ['SNS_TOPIC_ARN']

def lambda_handler(event, context):
    # S3 event details
    for record in event.get('Records', []):
        bucket = record['s3']['bucket']['name']
        key = record['s3']['object']['key']
        print(f"New file uploaded: s3://{bucket}/{key}")
        
        # Send notification via SNS
        message = f"New file uploaded: s3://{bucket}/{key}"
        sns_client.publish(
            TopicArn=SNS_TOPIC_ARN,
            Message=message,
            Subject="S3 Upload Event Notification"
        )
    return {
        'statusCode': 200,
        'body': json.dumps('Event processed successfully!')
    }
