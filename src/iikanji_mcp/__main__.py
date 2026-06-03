"""エントリポイント — MCP stdio サーバーとして起動する"""

from .server import build_server, emit_deprecation_warning


def main() -> None:
    emit_deprecation_warning()
    mcp = build_server()
    mcp.run()


if __name__ == "__main__":
    main()
