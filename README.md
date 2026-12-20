# Oxxultus Apps

[앱과 프로젝트 둘러보기](https://oxxultus.github.io/apps/)

앱 정보, 다운로드 주소, 미리보기 순서는 [_source/build.py](_source/build.py)에서 관리합니다. 이미지는 앱별 폴더에 두고 아래 명령으로 정적 페이지를 다시 생성합니다.

```sh
python3 _source/build.py
```

공통 스타일과 동작은 [store.css](store.css), [store.js](store.js)에 있습니다. 생성된 HTML과 변경한 파일을 함께 main에 푸시하면 GitHub Pages가 루트에서 배포합니다.
