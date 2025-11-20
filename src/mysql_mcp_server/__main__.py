#!/usr/bin/env python3
"""
Entry point for running mysql_mcp_server as a module.
This allows the package to be executed with: python -m mysql_mcp_server
"""

from mysql_mcp_server.server import main

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
