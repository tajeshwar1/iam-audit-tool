import boto3

iam = boto3.client("iam")

response = iam.list_attached_user_policies(
    UserName="audit-user"
)

print(response)