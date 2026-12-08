# AWS S3 File Upload Processing Using AWS Lambda

## Project Overview

This project demonstrates a serverless file-processing workflow using Amazon S3 and AWS Lambda.

Whenever a file is uploaded to an Amazon S3 bucket, an S3 event notification automatically triggers an AWS Lambda function. The Lambda function processes the event, extracts file metadata, identifies the file type, and logs the information in Amazon CloudWatch.

## Architecture

**Workflow:**

```text
Amazon S3 → S3 Event Notification → AWS Lambda → Amazon CloudWatch
```

For a visual architecture diagram, see [Architecture.MD](./Architecture.MD).

## AWS Services Used

- **Amazon S3:** Stores uploaded files.
- **AWS Lambda:** Executes Python code automatically when a file is uploaded.
- **IAM:** Manages permissions for Lambda execution and S3 invocation.
- **Amazon CloudWatch:** Stores execution logs and monitoring information.

## Features

- Automatic Lambda invocation on S3 file uploads.
- Detects newly created objects using S3 event notifications.
- Extracts bucket name and uploaded file name.
- Retrieves file size in bytes.
- Identifies PDF and HTML files.
- Logs file information in Amazon CloudWatch.
- Supports processing of multiple records in an event.

## Project Structure

```text
aws-s3-lambda-file-processor/
├── Readme.MD
├── Architecture.MD
├── lambda/
│   └── lambda.py
├── test-events/
│   └── test.json
├── screenshots/
│   ├── S3_bucket.png
│   ├── S3_trigger.png
│   ├── lambda_function.png
│   └── Cloudwatch_logs.png
└── .gitignore
```

## How It Works

1. A user uploads a file to the configured Amazon S3 bucket.
2. Amazon S3 generates an `ObjectCreated` event.
3. S3 sends the event notification to AWS Lambda.
4. Lambda receives the event in JSON format.
5. The Python function extracts the bucket name, file name, file size, and event type.
6. The function identifies whether the uploaded file is a PDF, HTML, or another file type.
7. Execution details are stored in Amazon CloudWatch.

## Sample Output

```text
Event: ObjectCreated:Put
Bucket: my-upload-trigger-bucket-786
File: test.pdf
Size: 102400 bytes
PDF file detected
```

## Setup and Configuration

### 1. Create an S3 Bucket

- Create an Amazon S3 bucket.
- Use the same AWS Region as your Lambda function.

### 2. Create an AWS Lambda Function

- Choose Python as the runtime.
- Configure an IAM execution role with CloudWatch logging permissions.
- Upload the Python code from [lambda/lambda.py](./lambda/lambda.py).

### 3. Configure the S3 Trigger

1. Open **Lambda** > **Configuration** > **Triggers**.
2. Add an Amazon S3 trigger.
3. Select your S3 bucket.
4. Choose **ObjectCreated** events.
5. Enable the trigger.

### 4. Upload a File

Upload a PDF, HTML, or other file to the S3 bucket.

### 5. Verify Execution

Open **CloudWatch** > **Log groups** > `/aws/lambda/<function-name>` to view the execution logs.

## Testing

A sample S3 event is available in [test-events/test.json](./test-events/test.json).

This event can be used to test the Lambda function through the AWS Lambda console.

## Screenshots

The `screenshots/` directory contains evidence of:

- S3 bucket configuration.
- Lambda function and Python code.
- S3 trigger configuration.
- Successful Lambda execution.
- CloudWatch execution logs.

## Key Learnings

- Understanding event-driven serverless architecture.
- Configuring S3 event notifications.
- Integrating Amazon S3 with AWS Lambda.
- Working with IAM execution roles and permissions.
- Processing JSON event data using Python.
- Monitoring serverless applications using CloudWatch.

## Future Enhancements

- Extract text from uploaded PDF documents.
- Store file metadata in Amazon DynamoDB.
- Send email notifications using Amazon SNS.
- Add file validation and error handling.
- Process uploaded files using additional AWS services.
