import os
from voidgate.core import VoidGate

# 1. SETUP (Simulating a Developer using our library)
# Paste your Upstash URL and Token here
os.environ["UPSTASH_REDIS_REST_URL"] = "https://neutral-bear-50799.upstash.io"
os.environ["UPSTASH_REDIS_REST_TOKEN"] = "AcZvAAIncDIwZWI0Yjc0MzUzMTM0ZmRmYTdkYWNiNjlkNTI3MTVmMHAyNTA3OTk"

# Initialize VoidGate for a fake project
vg = VoidGate(project_id="test-agent-001")

# 2. THE DANGEROUS TOOL
@vg.guard(tool_name="database_delete")
def delete_database():
    print(">>> DANGER: DELETING DATABASE... <<<")
    return "Database Deleted."

# 3. RUN IT
print("--- Attempt 1: Normal Execution ---")
try:
    delete_database()
    print("Success: Function ran.")
except Exception as e:
    print(f"Blocked: {e}")

print("\n--- NOW ACTIVATE THE KILL SWITCH ---")
print("Go to your Upstash Dashboard and set key 'kill_switch_active:test-agent-001' to 'true'")
input("Press Enter after you have set the Redis key...")

print("--- Attempt 2: Malicious Execution ---")
try:
    delete_database()
    print("Success: Function ran.")
except Exception as e:
    print(f"BLOCKED: {e}")