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
# Example:
# api_keys = {
#     "123e4567-e89b-12d3-a456-426614174000": {
#         "created_at": datetime.utcnow(),
#         "request_count": 0,
#     }
# }
