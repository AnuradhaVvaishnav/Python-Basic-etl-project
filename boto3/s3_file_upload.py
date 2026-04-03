#first we need to install boto3 and botocore using pip
#pip install boto3 botocore
#Step1 : Interact with aws s3 using boto3 module
#If we dont have aws credentials configured in our system then we can use the below code to set up the credentials
#Login aws manaement console and create a new user with programmatic access and attach the necessary permissions to acces s3   
# Then we can use the access key and secret key to set up the credentials in our code 
#we add users with default profile and then we can use the default profile to access the s3 bucket
#we can configuration aws CLI so first need to install aws CLI then Configure it using aws configure command and then we can use the default profile to access the s3 bucket

#Set up AWS credentials
#example of setting up credentials in code (not recommended for production use, use environment variables or AWS CLI configuration instead)
# boto3.setup_default_session(
#     aws_access_key_id='YOUR_ACCESS_KEY',
#     aws_secret_access_key='YOUR_SECRET_KEY',
#     region_name='YOUR_REGION'
# )
import boto3
from print import pprint

aws_management_console_url = boto3.session.Session(profile_name='default')
iam_console_client = aws_management_console_url.client('iam') # if we fetch all user from aws console then we can use iam client to fetch all users
iam_console_resource = aws_management_console_url.resource('iam') # if we fetch all user from aws console then we can use iam resource to fetch all users

#we can use the iam resource to fetch all users from aws console
for each_user in iam_console_resource.users.all():
    print(each_user.name)

#we can use the iam client to fetch all users from aws console
response = iam_console_client.list_users()
for each_user in response['Users']:
    print(each_user['UserName'])    

#we can also use the s3 client to interact with s3 bucket
s3_client = aws_management_console_url.client('s3')

#how to create a new s3 bucket
s3_client.create_bucket(
    ACL='private',
    Bucket='bucket_name'
    )

#we can use the s3 client to upload a file to s3 bucket
s3_client.upload_file('local_file_path', 'bucket_name', 's3_file_key')

#fetch all files from s3 bucket
response = s3_client.list_objects_v2(Bucket='bucket_name')
for each_file in response.get('Contents', []):
    print(each_file['Key'])

#fetch a specific file from s3 bucket
s3_client.download_file('bucket_name', 's3_file_key', 'local_file_path')

#PUT Object in s3 bucket
data = {'name': 'John Doe', 'age': 30}
s3_client.put_object(Bucket='bucket_name', Key='s3_file_key', Body=data)

#delete a specific file from s3 bucket
s3_client.delete_object(Bucket='bucket_name', Key='s3_file_key')

#get the data from s3 bucket
response = s3_client.get_object(Bucket='bucket_name', Key='s3_file_key')
data = response['Body'].read().decode('utf-8')
pprint(data) #it will print the data in a pretty format

#copy a file from one s3 bucket to another s3 bucket
copy_source = {
    'Bucket': 'source_bucket_name',
    'Key': 's3_file_key'
}
copy_file = s3_client.copy(copy_source, 'destination_bucket_name', 's3_file_key')
pprint(copy_file) #it will print the response of copy file operation


#we can also use the s3 resource to interact with s3 bucket
s3_resource = aws_management_console_url.resource('s3')
#we can use the s3 resource to upload a file to s3 bucket
s3_resource.Bucket('bucket_name').upload_file('local_file_path', 's3_file_key')
