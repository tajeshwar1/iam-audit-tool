import boto3
from datetime import datetime, timezone

iam = boto3.client("iam")

response = iam.list_access_keys(
    UserName="audit-user"
)

for key in response["AccessKeyMetadata"]:

    created = key["CreateDate"]

    age = (
        datetime.now(timezone.utc)
        - created
    ).days

    print(f"Key age: {age} days")