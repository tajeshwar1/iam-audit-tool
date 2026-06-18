from modules.mfa_check import check_mfa
from modules.accesskey_check import check_old_keys
from modules.admin_check import check_admin_users

print("AWS IAM Security Audit")
print("=" * 30)

all_findings = []

all_findings.extend(check_mfa())
all_findings.extend(check_old_keys())
all_findings.extend(check_admin_users())

if not all_findings:
    print("No findings detected.")
else:
    for finding in all_findings:
      print(f"\nUser: {finding['user']}")
      print(f"Severity: {finding['severity']}")
      print(f"Issue: {finding['issue']}")