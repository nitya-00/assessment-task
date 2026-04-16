from datetime import datetime

api_keys_db: dict[str, dict[str, datetime | int]] = {}
structure:
 {
   api_keys_db = {
    "123e4567-e89b-12d3-a456-426614174000": {
        "created_at": datetime.utcnow(),
        "request_count": 0
    }
}

}
