# AWS Secure Serverless Image Processing Pipeline

A production-ready architecture demonstrating how to process S3 objects using AWS Lambda within a strictly isolated private network.

## 🏛️ Architecture Overview
This project focuses on **Network Isolation** and **Data Security**. It uses VPC Peering and S3 Gateway Endpoints to ensure that image data never travels over the public internet.



### Key Features:
* **Zero Internet Exposure:** VPC-B has no Internet Gateway (IGW) or NAT Gateway.
* **Cost Efficiency:** Utilizes S3 Gateway Endpoints to avoid NAT Gateway hourly charges.
* **Granular Security:** S3 Bucket Policies explicitly restrict access to the specific VPC Endpoint ID.
* **Event-Driven:** Automatic image resizing triggered by S3 uploads.

## 📁 Project Structure
* `src/`: Contains the Python Lambda function code.
* `architecture/`: High-level system design diagram.
* `policies/`: JSON templates for S3 Bucket Policies and IAM Roles.
* `layer/`: Documentation for the Pillow (PIL) library dependency.

## 🛠️ Tech Stack
* **Cloud:** AWS (S3, Lambda, VPC, VPC Peering)
* **Language:** Python 3.12
* **Library:** Pillow (for image manipulation)

## 🚀 How It Works
1. **Upload:** An image is uploaded to the Source S3 Bucket via the web interface in VPC-A.
2. **Trigger:** S3 sends an event to the Lambda function residing in VPC-B's private subnet.
3. **Process:** Lambda fetches the image via the **S3 Gateway Endpoint**, resizes it using the **Pillow** library, and saves it to the Processed Bucket.
4. **Security:** Every step occurs within the AWS private network, verified by VPC Endpoint conditions.

---
*Created by Om Tapdiya*