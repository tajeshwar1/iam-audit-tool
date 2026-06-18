import boto3

iam = boto3.client("iam")

response = iam.list_access_keys(
    UserName="audit-user"
)

for key in response["AccessKeyMetadata"]:
    print("Status:", key["Status"])
    print("Created:", key["CreateDate"])
    print("-" * 30)