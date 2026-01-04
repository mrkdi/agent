from __future__ import annotations

from longraph_demon.graph import build_app


def main() -> None:
    app = build_app()
    result = app.invoke({"messages": []})
    for line in result["messages"]:
        print(line)
