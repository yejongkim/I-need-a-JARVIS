# I-need-a-JARVIS
자비스가 필요해! 

## 프로젝트 설명
화성에 고립된 한송희 박사의 일상을 음성으로 기록하는 JARVIS 시스템입니다.

## 기능
- 시스템 마이크를 통한 음성 녹음
- 녹음 파일을 `년월일-시간분초.wav` 형태로 저장
- 전체 녹음 파일 목록 조회
- 특정 날짜 범위의 녹음 파일 조회

## 설치 방법

### 1. 필요한 라이브러리 설치
```bash
pip install -r requirements.txt
```

### 2. macOS에서 PyAudio 설치 시 오류가 발생하는 경우
```bash
brew install portaudio
pip install pyaudio
```

## 실행 방법
```bash
python jarvis.py
```

## 사용 방법
1. 프로그램 실행 후 메뉴에서 원하는 기능을 선택합니다.
2. 음성 녹음: 원하는 시간(초)을 입력하여 녹음합니다.
3. 녹음 파일 목록 보기: 모든 녹음 파일을 확인합니다.
4. 특정 날짜 범위 녹음 파일 보기: 시작 날짜와 종료 날짜를 입력하여 해당 기간의 녹음 파일을 확인합니다.

## 파일 구조
```
I-need-a-JARVIS/
├── jarvis.py          # 메인 프로그램
├── requirements.txt   # 필요한 패키지 목록
├── README.md          # 프로젝트 설명서
└── records/           # 녹음 파일 저장 폴더 (자동 생성)
    └── YYYYMMDD-HHMMSS.wav
```

## 개발 환경
- Python 3.x
- PEP 8 코딩 스타일 가이드 준수
