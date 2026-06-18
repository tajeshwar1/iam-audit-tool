import boto3
from datetime import datetime, timezone

def check_old_keys():

    iam = boto3.client("iam")

    findings = []

    users = iam.list_users()["Users"]

    for user in users:

        username = user["UserName"]

        keys = iam.list_access_keys(
            UserName=username
        )["AccessKeyMetadata"]

        for key in keys:

            age = (
                datetime.now(timezone.utc)
                - key["CreateDate"]
            ).days

            if age > 90:

                findings.append({
                    "user": username,
                    "issue": f"Access key is {age} days old",
                    "severity": "MEDIUM"
                })

    return findings