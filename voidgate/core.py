import os
import time
import functools
from upstash_redis import Redis

class VoidGate:
    def __init__(self, project_id: str, redis_url: str = None, redis_token: str = None):
        self.project_id = project_id
        self._url = redis_url or os.environ.get("UPSTASH_REDIS_REST_URL")
        self._token = redis_token or os.environ.get("UPSTASH_REDIS_REST_TOKEN")
        
        if not self._url or not self._token:
            raise ValueError("VoidGate Error: Missing Upstash Redis Credentials.")

        self.redis = Redis(url=self._url, token=self._token)

    def guard(self, tool_name: str = "unknown_tool"):
        def decorator(func):
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                kill_key = f"kill_switch_active:{self.project_id}"
                should_block = False
                block_reason = ""

                # 1. CHECK REDIS (Protected by Try/Except for Connection Issues)
                try:
                    # Check Kill Switch
                    kill_flag = self.redis.get(kill_key)
                    
                    # Normalize the flag (Redis can return strings, bytes, or booleans)
                    if kill_flag in ["true", "True", "1", 1, True, b"true", b"1"]:
                        should_block = True
                        block_reason = "Remote Kill Switch Active"
                    
                    # Log the attempt (Fire and Forget)
                    # In a real app, use a background thread for this to avoid latency
                    try:
                        self.redis.lpush(f"logs:{self.project_id}", f"[{time.time()}] Access: {tool_name}")
                        self.redis.ltrim(f"logs:{self.project_id}", 0, 99)
                    except:
                        pass # Logging failure should not stop the app

                except Exception as e:
                    # If Redis is down, we print a warning but usually ALLOW execution (Fail Open)
                    # unless you want maximum security (Fail Closed).
                    print(f"[VOIDGATE WARNING] Connection to Remote Brain failed: {e}")

                # 2. ENFORCE BLOCKING (Outside the Try/Except)
                if should_block:
                    print(f"\n[VOIDGATE BLOCKED] {block_reason} for Project: {self.project_id}")
                    # We raise the error here, and it CANNOT be caught by the internal try/except
                    raise PermissionError(f"VoidGate Security: Execution blocked by {block_reason}")

                # 3. EXECUTE TOOL
                return func(*args, **kwargs)
            return wrapper
        return decorator