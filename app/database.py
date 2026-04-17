from datetime import datetime

api_keys: dict[str, dict[str, datetime | int]] = {}
# Structure:
# {
#   api_key: {
#       "created_at": datetime,
#       "request_count": int
#   }
# }
#

