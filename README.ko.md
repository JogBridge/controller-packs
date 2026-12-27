<p align="center"><img src="https://raw.githubusercontent.com/JogBridge/.github/main/profile/assets/jogbridge.png?v=2" width="64" alt=""></p>
<h1 align="center">JogBridge 컨트롤러 팩</h1>
<p align="center"><a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <strong>한국어</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a></p>

[Windows 다운로드](https://jogbridge.riyo.me/?lang=ko#download) · [데모](https://jogbridge.riyo.me/?lang=ko#demo) · [지원 기기](https://jogbridge.riyo.me/?lang=ko#controllers) · [업데이트 내역](https://jogbridge.riyo.me/?lang=ko#updates)

Windows 버전은 105개 모델의 레이아웃을 제공합니다. 기종과 세대를 확인하세요. LED 및 레벨 미터 출력은 모델에 따라 다릅니다.

아래 네 개의 팩을 이 저장소에서 제공합니다. S2 MK1은 인식, 입력 상태와 드라이버 쓰기를 실기에서 확인했습니다. 다른 세 팩은 모의 테스트만 거쳤습니다.

| 모델 | MIDI / HID | 컨트롤 |
|---|---|---|
| [Traktor Kontrol S2 MK1](packs/s2) | HID | 73 |
| [Traktor Kontrol S4 MK3](packs/s4mk3) | HID | 145 |
| [DDJ-FLX4](packs/flx4) | MIDI | 80 |
| [Mixstream Pro](packs/mixstream) | MIDI | 67 |

![Pack editor](assets/physical-layout.png)

## 팩 설치 및 제작

압축을 풀고 **Pack editor → Import**에서 `manifest.json`이 있는 폴더를 선택합니다. 중복 ID는 가져올 수 없습니다. 기본 팩을 편집할 때는 **Save copy**를 사용하세요. 우선 **Virtual device**로 확인하세요.

[MIDI 예제](examples/two-controls)는 채널 1의 노트 36과 CC 19를 사용합니다. `manifest.json`에 고유 ID와 버전, `layout.json`에 왼쪽 위 기준의 중심 좌표와 mm 치수, `inputs.json`에 입력을 정의하세요. `outputs.json`에는 확인한 출력만 넣고 입력 전용이면 `{}`를 사용하세요. `capabilities.json`에 검증 상태를 적고 이미지는 `assets/`에 넣습니다.

기존 ID를 유지하고 **Guides**에서 간섭을 확인하세요. Python 3.10 이상으로 `python tools/check_packs.py`를 실행한 뒤 출처와 테스트 범위를 적어 PR을 제출하세요. [라이선스 안내](NOTICES.md)를 확인해 주세요.

[다운로드](https://github.com/JogBridge/releases/blob/main/README.ko.md) · [팩 제작](https://github.com/JogBridge/controller-packs/blob/main/README.ko.md) · [커뮤니티](https://github.com/JogBridge/community/blob/main/README.ko.md) · [질문하기](https://github.com/JogBridge/community/discussions)
