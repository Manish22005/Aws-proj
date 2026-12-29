import os
import json
import boto3
import subprocess
import tempfile
import imageio_ffmpeg
import uuid

s3 = boto3.client("s3")
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def lambda_handler(event, context):
    try:
        bucket = os.environ["BUCKET_NAME"]
        key = event.get("key")

        if not key or not key.startswith("audio/input/"):
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Invalid file key"})
            }

        with tempfile.TemporaryDirectory() as temp_dir:
            input_file = os.path.join(temp_dir, "input")
            output_file = os.path.join(temp_dir, "output.mp3")

            s3.download_file(bucket, key, input_file)

            subprocess.run([
                FFMPEG,
                "-y",
                "-loglevel", "error",
                "-i", input_file,
                "-vn",
                "-codec:a", "libmp3lame",
                "-b:a", "192k",
                output_file
            ], check=True, timeout=120)

            output_key = f"audio/output/{uuid.uuid4()}.mp3"

            s3.upload_file(
                output_file,
                bucket,
                output_key,
                ExtraArgs={"ContentType": "audio/mpeg"}
            )

            download_url = s3.generate_presigned_url(
                "get_object",
                Params={
                    "Bucket": bucket,
                    "Key": output_key
                },
                ExpiresIn=3600
            )

            return {
                "statusCode": 200,
                "body": json.dumps({
                    "message": "Conversion successful",
                    "download_url": download_url
                })
            }

    except Exception as error:
        print(f"Error: {error}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(error)})
        }