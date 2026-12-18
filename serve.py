import argparse
import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path


HOST = "127.0.0.1"
DEFAULT_PORT = 8000


def parse_port() -> int:
    parser = argparse.ArgumentParser(description="꼬마 게임 놀이터 로컬 서버")
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.getenv("PORT", DEFAULT_PORT)),
        help=f"사용할 포트 번호 (기본값: {DEFAULT_PORT})",
    )
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("포트 번호는 1부터 65535 사이여야 합니다.")
    return args.port


def main() -> None:
    port = parse_port()
    root = Path(__file__).resolve().parent
    handler = lambda *args, **kwargs: SimpleHTTPRequestHandler(
        *args,
        directory=str(root),
        **kwargs,
    )

    server = ThreadingHTTPServer((HOST, port), handler)
    print(f"게임 서버 실행 중: http://localhost:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
