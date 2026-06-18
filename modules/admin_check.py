import boto3

def check_admin_users():

    iam = boto3.client("iam")

    findings = []

    users = iam.list_users()["Users"]

    for user in users:

        username = user["UserName"]

        policies = iam.list_attached_user_policies(
            UserName=username
        )["AttachedPolicies"]

        for policy in policies:

            if policy["PolicyName"] == "AdministratorAccess":

                findings.append({
                    "user": username,
                    "issue": "Administrator privileges assigned",
                    "severity": "HIGH"
                })

    return findings