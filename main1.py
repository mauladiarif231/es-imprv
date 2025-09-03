import services1 as servicesClient
import service_s31 as serviceS3Client
import sys
import json
import time
import os
from datetime import datetime
import traceback

sys.path.append(os.path.dirname(os.path.abspath(os.path.join(__file__,'../')))+'/email')

try:
    print(datetime.now())

    # Clear temp_folder for testing bucket
    serviceS3Client.delete_objects_from_s3_folder('ruparupa-testing','structured/elasticsearch/temp_folder/')
    print('Cleared temp_folder in testing bucket')

    total_chunk = servicesClient.execute_task_simplified()
    print(f"Total chunks processed: {total_chunk}")

    print('Finished flattening')
    print(datetime.now())

    if total_chunk > 0:
        today = datetime.today().date().strftime('%Y%m%d')

        # Backup old data
        serviceS3Client.copy_s3_folder('s3://ruparupa-testing/structured/elasticsearch/curated/',
                                     's3://ruparupa-testing/structured/elasticsearch/backup/'+today+'/')

        print('Moving data from temp to curated')
        print(datetime.now())

        # Clear curated object
        serviceS3Client.delete_objects_from_s3_folder('ruparupa-testing','structured/elasticsearch/curated/')

        try :
            print('Copying temp_folder to curated')
            print(datetime.now())
            # Dump temp_folder to curated DL
            serviceS3Client.copy_s3_folder('s3://ruparupa-testing/structured/elasticsearch/temp_folder/',
                                         's3://ruparupa-testing/structured/elasticsearch/curated/')
        except Exception as e:
            if 'SlowDown' in str(e):
                time.sleep(600)
                serviceS3Client.copy_s3_folder('s3://ruparupa-testing/structured/elasticsearch/temp_folder/',
                                             's3://ruparupa-testing/structured/elasticsearch/curated/')
            else :
                raise ValueError("Something is problem when copy data /temp to /curated"+str(e))

        print('Process completed successfully')
        print(datetime.now())

except Exception as e:
    error_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    error_message = str(e)
    script_path = os.path.abspath(sys.argv[0])
    exc_type, exc_value, exc_tb = sys.exc_info()
    line_number = exc_tb.tb_lineno
    full_traceback = ''.join(traceback.format_exception(exc_type, exc_value, exc_tb))

    BODY_TEXT = (
        "We have an issue, please check the details below\n\n"
        f"🕒 Error Time: {error_time}\n"
        f"📂 Script: {script_path}\n"
        f"💬 Error Message: {error_message}\n"
        f"📍 Line: {line_number}\n\n"
        f"📄 {full_traceback}"
    )[:1900]

    print(BODY_TEXT)
