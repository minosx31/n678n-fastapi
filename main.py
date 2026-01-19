"""
n678n Platform - Gateway/Launcher
This file can serve as a gateway or just documentation for running individual services
"""

print("""
n678n Platform - Microservices Architecture

Available Services:
===================

1. Approval Service (Port 8001)
   Run: uvicorn approval_service.main:app --reload --port 8001
   
2. Configuration Service (Port 8002)
   Run: uvicorn config_service.main:app --reload --port 8002

For development, you can run both services simultaneously in separate terminals.
See README.md for detailed setup instructions.
""")
