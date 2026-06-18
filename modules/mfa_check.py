import boto3

def check_mfa():

    iam = boto3.client("iam")

    findings = []

    users = iam.list_users()["Users"]

    for user in users:

        username = user["UserName"]

        devices = iam.list_mfa_devices(
            UserName=username
        )["MFADevices"]

        if len(devices) == 0:

          findings.append({
             "user": username,
            "issue": "MFA not enabled",
            "severity": "HIGH"
        })

    return findings