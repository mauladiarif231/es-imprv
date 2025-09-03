import boto3
import pandas as pd
from io import BytesIO

def copy_s3_object(source_bucket, source_key, dest_bucket, dest_key):
    """Copy single S3 object"""
    s3 = boto3.client('s3')
    copy_source = {'Bucket': source_bucket, 'Key': source_key}
    s3.copy_object(CopySource=copy_source, Bucket=dest_bucket, Key=dest_key)

def copy_s3_folder(source, dest):
    """Copy entire S3 folder from source to destination"""
    s3 = boto3.client('s3')
    paginator = s3.get_paginator('list_objects_v2')
    source_bucket, source_prefix = source.replace("s3://", "").split("/", 1)
    dest_bucket, dest_prefix = dest.replace("s3://", "").split("/", 1)

    print(f"Copying from {source} to {dest}")

    # Iterate over all objects in the source folder and copy them
    copied_count = 0
    for page in paginator.paginate(Bucket=source_bucket, Prefix=source_prefix):
        if 'Contents' in page:
            for obj in page['Contents']:
                source_key = obj['Key']
                dest_key = source_key.replace(source_prefix, dest_prefix, 1)
                copy_s3_object(source_bucket, source_key, dest_bucket, dest_key)
                copied_count += 1

    print(f"Successfully copied {copied_count} objects")

def delete_objects_from_s3_folder(bucket_name, folder_prefix):
    """Delete all objects in specified S3 folder"""
    s3 = boto3.client('s3')
    paginator = s3.get_paginator('list_objects_v2')

    print(f"Deleting objects from s3://{bucket_name}/{folder_prefix}")

    deleted_count = 0
    # List all objects in the specified folder
    for page in paginator.paginate(Bucket=bucket_name, Prefix=folder_prefix):
        if 'Contents' in page:
            # Prepare a list of objects to be deleted
            objects_to_delete = [{'Key': obj['Key']} for obj in page['Contents']]
            # Delete objects
            if objects_to_delete:
                s3.delete_objects(
                    Bucket=bucket_name,
                    Delete={'Objects': objects_to_delete}
                )
                deleted_count += len(objects_to_delete)

    print(f"Successfully deleted {deleted_count} objects")

def get_last_subfolder_name(bucket_name, parent_folder_prefix):
    """Get list of subfolder names under parent folder"""
    s3 = boto3.client('s3')
    if not parent_folder_prefix.endswith('/'):
        parent_folder_prefix += '/'
    response = s3.list_objects_v2(
        Bucket=bucket_name,
        Prefix=parent_folder_prefix,
        Delimiter='/'
    )
    subfolder_names = []
    if 'CommonPrefixes' in response:
        for prefix in response['CommonPrefixes']:
            subfolder_name = [segment for segment in prefix['Prefix'].split('/') if segment][-1]
            subfolder_names.append(subfolder_name)

    return subfolder_names

def list_files_in_folder(bucket_name, folder_prefix):
    """List all files in S3 folder"""
    s3 = boto3.client('s3')
    paginator = s3.get_paginator('list_objects_v2')

    filenames = []

    for page in paginator.paginate(Bucket=bucket_name, Prefix=folder_prefix):
        if 'Contents' in page:
            for obj in page['Contents']:
                filenames.append(obj['Key'])

    return filenames

def s3_file_to_dataframe(bucket_name, file_key):
    """Read parquet file from S3 to DataFrame"""
    s3 = boto3.client('s3')
    obj = s3.get_object(Bucket=bucket_name, Key=file_key)
    data = BytesIO(obj['Body'].read())

    df = pd.read_parquet(data)

    return df
