# AWS Serverless Media to MP3 Converter

A serverless media processing application that converts uploaded video and audio files into MP3 using AWS Lambda, Amazon S3, Docker and FFmpeg.

## Features

- Video to MP3 conversion
- 192 kbps audio encoding
- Private S3 storage
- Temporary download links
- Automatic file expiration
- Containerized serverless processing
- Infrastructure as Code

## Architecture

```mermaid
flowchart TD
    A[User] --> B[Upload Media to S3]
    A --> C[Invoke AWS Lambda]
    B --> D[Input Storage]
    D --> C
    E[Amazon ECR] --> C
    C --> F[FFmpeg Processing]
    F --> G[S3 MP3 Storage]
    G --> H[Presigned Download URL]
    H --> I[Download MP3]
    C --> J[CloudWatch Logs]
```

## Technology Stack

| Technology | Responsibility |
|---|---|
| Python | Application logic |
| AWS Lambda | Serverless execution |
| Amazon S3 | Media storage |
| Amazon ECR | Docker image registry |
| Docker | Containerization |
| FFmpeg | Audio conversion |
| AWS SAM | Infrastructure deployment |
| CloudWatch | Logging and monitoring |
| IAM | Access management |

## Deployment

```bash
sam build
sam deploy --guided
```

## Usage

Upload a video to the audio/input/ prefix of the deployed S3 bucket.

Invoke Lambda using this event:

```json
{
  "key": "audio/input/input.mp4"
}
```

The converted MP3 is stored under audio/output/.

## Testing

- Successfully deployed in Mumbai region
- Verified media upload and MP3 conversion
- Verified S3 download and CLI-generated presigned URL
- Lambda-generated download URL requires further troubleshooting

## Future Enhancements

- Web-based drag-and-drop interface
- API Gateway integration
- Automatic S3 event triggers
- Audio quality selection
- Batch processing

## Author

[Rupesh](https://github.com/Mr-Rupesh)
