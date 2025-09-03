import pandas as pd
import boto3
import json
import secrets2

# Load secrets for AWS credentials
ec2_secret = json.loads(secrets2.get_secret())

def upload_to_s3_testing(data, table_name, partition):
    """Upload data to S3 testing bucket"""
    ACCESS_KEY = ec2_secret['ACCESS_KEY']
    SECRET_KEY = ec2_secret['SECRET_KEY']

    print(f'Uploading {table_name} to S3 Testing Bucket (partition {partition})..')

    bucket = 'ruparupa-testing'

    try:
        if not data or (isinstance(data, pd.DataFrame) and data.empty):
            print(f'No data for {table_name}!')
            return

        # Convert to DataFrame if it's a list of dictionaries
        if isinstance(data, list):
            if not data:  # Empty list
                print(f'Empty list for {table_name}!')
                return
            df = pd.DataFrame(data)
        else:
            df = data

        # Upload to S3 as parquet
        s3_path = f's3://{bucket}/structured/elasticsearch/temp_folder/{table_name}/{table_name}_partition_{partition}.parquet'
        df.astype(str).to_parquet(s3_path, index=False, engine='pyarrow')

        print(f'Successfully uploaded {table_name} with {len(df)} records')

    except Exception as e:
        print(f'Failed to upload {table_name}: {str(e)}')

def insert_to_s3_only(prepared_data, init):
    """Insert all table data to S3 only (no MySQL)"""

    # Mapping prepared_data to table names based on the original mapping structure
    table_mapping = [
        ('can_gosend', prepared_data[0]),
        ('delivery_method', prepared_data[1]),
        ('product_flat_all', prepared_data[2]),
        ('product_flat', prepared_data[3]),
        ('product_flat_2_attribute_variant', prepared_data[4]),
        ('product_flat_2_gtins_variant', prepared_data[5]),
        ('product_flat_image', prepared_data[6]),
        ('product_flat_video', prepared_data[7]),
        ('express_courier', prepared_data[8]),
        ('lock_express_courier', prepared_data[9]),
        ('product_flat_2_attribute', prepared_data[10]),
        ('product_flat_2_category', prepared_data[11]),
        ('product_flat_2_category_ahi', prepared_data[12]),
        ('product_flat_2_category_hci', prepared_data[13]),
        ('product_flat_2_category_tgi', prepared_data[14]),
        ('product_flat_extra_info', prepared_data[15]),
        ('product_flat_image_transparent', prepared_data[16])
    ]

    print(f'Processing batch {init} - uploading to S3...')

    for table_name, table_data in table_mapping:
        if table_data:  # Only process if there's data
            upload_to_s3_testing(table_data, table_name, init)
