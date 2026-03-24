import sys # <--- Need this!
import os
import io
import boto3

# Tell Python where to find the 'Pillow' library you uploaded
sys.path.append(os.path.join(os.getcwd(), "python"))

from PIL import Image

s3 = boto3.client('s3')

def lambda_handler(event, context):
    # 1. Identify the file from the S3 event
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']
    dest_bucket = "employee-processed-image-12520002"

    # 2. Grab the image via the VPC Endpoint
    response = s3.get_object(Bucket=bucket, Key=key)
    image_content = response['Body'].read()

    # 3. Use the Pillow library to resize
    with Image.open(io.BytesIO(image_content)) as img:
        img.thumbnail((300, 300))
        
        buffer = io.BytesIO()
        img.save(buffer, format=img.format)
        buffer.seek(0)

        # 4. Push it to the second bucket
        s3.put_object(
            Bucket=dest_bucket,
            Key=f"resized-{key}",
            Body=buffer,
            ContentType=response['ContentType']
        )

    return {"status": "Success"}