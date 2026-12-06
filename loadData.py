import boto3

# IAM CREDENTIALS : IAM helps python code to connect AWS S3


#S3-DETAILS
BUCKET_NAME = "today-bucket-forsnowflake-001"
LOCAL_FILE_NAME = r"C:\Users\alvin\OneDrive\Desktop\assignment-DE1\data\eCommercedataset.csv"
S3_FILE_NAME = "s3ecommerce-dataset.csv"


# try:
#    # CONNECT TO S3 BUCKET
#    s3Connection = boto3.client(
#        "s3",
#        aws_access_key_id = AWS_ACCESS_KEY,
#        aws_secret_access_key = AWS_SECRET_KEY,
#        region_name = "ap-south-1"
#    )
#    if s3Connection:
#       print("Connected To S3")
# except Exception as e:
#    print("Failed",e)


try:
   # CONNECT TO S3 BUCKET
   s3Connection = boto3.client(
       "s3",
       region_name = "ap-southeast-1"
   )
   print("Connected To S3")
   try:
       # upload file in to s3 bucket
       s3Connection.upload_file(
           LOCAL_FILE_NAME,
           'today-bucket-forsnowflake-001',
           's3ecommerce-dataset.csv'
       )
       print("File uploaded into s3 bucket")
   except Exception as e:
       print("Failed to upload data into s3 bucket",e)

except Exception as e:
   print("Failed to Connect S3")
