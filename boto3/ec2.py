import boto3

aws_management_console_url = boto3.session.Session(profile_name='default')
ec2_client = aws_management_console_url.client('ec2')

# Fetch all EC2 instances Ids
response = ec2_client.describe_instances()
for reservation in response['Reservations']:
    for instance in reservation['Instances']:
        print(instance['InstanceId'])

        # Fetch instance tags
        tags = instance.get('Tags', [])
        for tag in tags:
            print(f"    {tag['Key']}: {tag['Value']}")

#lunch a new EC2 instance
# response = ec2_client.run_instances(
#     ImageId='ami-0abcdef1234567890',  # Replace with a valid AMI ID
#     InstanceType='t2.micro',
#     MinCount=1,
#     MaxCount=1
# ) 

#how to operate EC2 instance
# Start an EC2 instance
response = ec2_client.start_instances(
    InstanceIds=['i-0abcdef1234567890']  # Replace with a valid instance ID
)

# Stop an EC2 instance
response = ec2_client.stop_instances(
    InstanceIds=['i-0abcdef1234567890']  # Replace with a valid instance ID
)

#terminate an EC2 instance
response = ec2_client.terminate_instances(
    InstanceIds=['i-0abcdef1234567890']  # Replace with a valid instance ID
)
