
class AuditUrlBuilder:

    def __init__(self, base_url: str):
        if not base_url:
            raise ValueError("Base URL is required")
        self.base_url = base_url.rstrip('/')

    def build_audit_url(self, audit_id: str) -> str:
        return f"{self.base_url}/approval/audit/{audit_id}"