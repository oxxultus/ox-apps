# Oxxultus Apps

[앱과 프로젝트 둘러보기](https://oxxultus.github.io/ox-apps/)

앱 정보, 다운로드 주소, 미리보기 순서는 [_source/build.py](_source/build.py)에서 관리합니다. 이미지는 앱별 폴더에 두고 아래 명령으로 정적 페이지를 다시 생성합니다.

```sh
python3 _source/build.py
```

공통 스타일과 동작은 [store.css](store.css), [store.js](store.js)에 있습니다. 생성된 HTML과 변경한 파일을 함께 main에 푸시하면 GitHub Pages가 루트에서 배포합니다.

## 릴리스 자동 표시

BetterMac, Cadre, Passage의 상세 페이지는 방문 시 GitHub의 최신 정식 릴리스를 조회합니다. BetterMac은 업로드가 완료된 ARM64 또는 AArch64 DMG를 우선하고, 없으면 Universal DMG를 선택합니다. 파일명은 `-arm64.dmg`처럼 아키텍처로 끝나야 합니다. Cadre는 `Cadre-mac-arm64.zip`, Passage는 `Passage-macOS-arm64.zip`만 선택합니다. 두 파일 모두 Apple Silicon용입니다. 릴리스 노트는 앞부분을 최대 420자까지 표시하고 전체 원문을 연결합니다.

조회 실패 시 같은 브라우저에서 마지막으로 확인한 버전을 사용합니다. 저장된 버전이 없거나 JavaScript가 꺼져 있으면 빌드에 포함된 기본 다운로드를 사용합니다. 정식 릴리스마다 카탈로그를 재배포할 필요는 없습니다.
