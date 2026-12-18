# 꼬마 게임 놀이터

아이들이 즐길 수 있는 브라우저 게임 모음입니다.

## 게임 바로가기

**[꼬마 게임 놀이터 열기](https://juan0125.github.io/kids-game-playground/)**

## 게임 목록

- 🐹 **햄찌의 드라이브**: 좌우로 이동하며 별과 당근을 모으는 게임
- 🔢 **숫자 타일 깨기**: 숫자 순서대로 타일을 깨는 퍼즐 게임
- 🥏 **날아라 원반 깨기**: 양쪽에서 날아오는 원반을 터치하고 폭탄을 피하는 게임
- 🐼 **동물 짝 맞추기**: 처음 5초간 카드를 확인하고, 1인 또는 2인으로 같은 동물 짝을 맞추는 게임
- 🚧 **새 게임 공사중**: 새로운 재미있는 게임을 준비하는 자리

## 실행 방법

GitHub Pages 주소로 바로 접속하거나, 저장소의 `index.html`을 브라우저에서 열면 됩니다.

로컬에서 확인하려면 저장소 폴더에서 간단한 웹 서버를 실행할 수 있습니다.

```bash
uv run python serve.py
```

다른 포트로 실행하려면 `--port` 옵션을 사용하세요.

```bash
uv run python serve.py --port 8123
```

환경변수로 지정할 수도 있습니다.

```bash
PORT=8123 uv run python serve.py
```

Windows PowerShell에서는 다음과 같이 실행합니다.

```powershell
$env:PORT = "8123"
uv run python serve.py
```

처음 실행할 때 필요한 Python 환경은 UV가 자동으로 준비합니다.

브라우저에서 `http://localhost:8000`으로 접속하세요.
