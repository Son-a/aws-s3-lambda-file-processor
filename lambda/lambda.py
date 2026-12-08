import json
import urllib.parse

def lambda_handler(event, context):
    print("Event received:", json.dumps(event))

    for record in event['Records']:
        bucket = record['s3']['bucket']['name']
        key = urllib.parse.unquote_plus(record['s3']['object']['key'])
        size = record['s3']['object'].get('size', 'unknown')
        event_name = record['eventName']

        print(f"Event: {event_name}")
        print(f"Bucket: {bucket}")
        print(f"File: {key}")
        print(f"Size: {size} bytes")

        if key.lower().endswith('.pdf'):
            print("PDF file detected")
        elif key.lower().endswith('.html'):
            print("HTML file detected")
        else:
            print("Other file type detected")

    return {
        'statusCode': 200,
        'body': json.dumps('Processed successfully')
    }