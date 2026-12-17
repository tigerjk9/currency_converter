# 파이썬 환율 변환기 수업 예제

파이썬으로 환율을 다루는 세 가지 수업 예제입니다.
라이브러리로 환율을 계산하는 방법과, 웹 페이지에서 환율을 직접 가져오는(웹 스크래핑) 방법을 배웁니다.

## 수업 구성

| 파일 | 배우는 내용 |
| --- | --- |
| `main7-1.py` | `CurrencyConverter` 라이브러리가 다루는 통화 목록을 알파벳 순서로 정렬해 출력합니다. 더 이상 환율이 발표되지 않는 통화에는 `*` 표시를 붙입니다. |
| `main7-2.py` | 유럽중앙은행(ECB)의 최신 환율 파일을 받아 1달러를 원화로 바꿉니다. 인터넷이 안 되면 라이브러리에 들어 있는 환율 데이터로 대신 계산합니다. |
| `main7-3.py` | `requests` 와 `BeautifulSoup` 으로 investing.com 페이지에서 유로/원 환율을 읽어 옵니다. |
| `sample_eur_krw.html` | `main7-3.py` 의 HTML 분석 부분을 인터넷 없이 연습하는 가짜 페이지입니다. 아래 "샘플 파일로 연습하기"를 참고해 주세요. |

## 준비하기

Python 3.10 이상이 필요합니다. 프로젝트 폴더에서 가상환경을 만들고 필요한 패키지를 설치합니다.

### Windows

```bat
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

PowerShell에서 `activate` 가 실행되지 않으면 명령 프롬프트(cmd)에서 하거나,
가상환경을 켜지 않고 `.venv\Scripts\python main7-1.py` 처럼 바로 실행해도 됩니다.

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 설치 이름과 import 이름이 다릅니다

`pip install` 할 때 쓰는 이름과 코드에서 `import` 할 때 쓰는 이름이 다른 패키지가 있습니다.
설치할 때는 왼쪽 이름을 써 주세요. `requirements.txt` 로 설치하면 신경 쓰지 않아도 됩니다.

| 설치할 때 (`pip install ...`) | 코드에서 쓸 때 |
| --- | --- |
| `CurrencyConverter` | `from currency_converter import CurrencyConverter` |
| `beautifulsoup4` | `from bs4 import BeautifulSoup` |
| `requests` | `import requests` |

## 실행하기

가상환경을 켠 상태에서 다음처럼 실행합니다. (가상환경을 켜면 Windows에서도 `python` 으로 실행할 수 있습니다.)

```bash
python main7-1.py
python main7-2.py
python main7-3.py
```

### 출력 예시

숫자와 날짜는 실행하는 날과 설치한 라이브러리 버전에 따라 달라집니다.

`main7-1.py`

```text
사용할 수 있는 통화: 42개 (내장 데이터 기준일 2026-11-23)

AUD   BGN*  BRL   CAD   CHF   CNY   CYP*  CZK   DKK   EEK*
EUR   GBP   HKD   HRK*  HUF   IDR   ILS   INR   ISK   JPY
KRW   LTL*  LVL*  MTL*  MXN   MYR   NOK   NZD   PHP   PLN
ROL*  RON   RUB*  SEK   SGD   SIT*  SKK*  THB   TRL*  TRY
USD   ZAR

* 표시 12개는 ECB가 더 이상 환율을 발표하지 않는 통화입니다. (괄호 안은 마지막 날짜)
  BGN (2025-12-31)   CYP (2007-12-31)   EEK (2010-12-31)   HRK (2022-12-30)
  LTL (2014-12-31)   LVL (2013-12-31)   MTL (2007-12-31)   ROL (2005-06-30)
  RUB (2022-03-01)   SIT (2006-12-29)   SKK (2008-12-31)   TRL (2004-12-31)
```

`main7-2.py` (최신 환율을 받았을 때)

```text
1 USD = 1,348.85 KRW (기준일 2026-11-23, ECB 최신 데이터)
```

`main7-2.py` (인터넷이 안 될 때)

```text
[안내] 최신 환율을 받지 못했습니다: 인터넷에 연결되어 있지 않거나, 네트워크가 ECB 서버 접속을 막고 있습니다.
[안내] 라이브러리에 들어 있는 환율 데이터로 대신 계산합니다.
1 USD = 1,348.85 KRW (기준일 2026-11-23, 내장 데이터)
```

`main7-3.py` (페이지를 잘 읽었을 때)

```text
1,612.35
```

## 내장 데이터와 URL 다운로드

`CurrencyConverter` 는 환율 데이터를 두 가지 방법으로 준비할 수 있습니다.

| 만드는 방법 | 쓰는 데이터 | 특징 |
| --- | --- | --- |
| `CurrencyConverter()` | 라이브러리를 설치할 때 함께 들어온 ECB 환율 (1999년부터) | 인터넷이 없어도 됩니다. 라이브러리를 설치(업데이트)한 날까지의 환율만 있습니다. `pip install -U CurrencyConverter` 로 업데이트할 수 있습니다. |
| `CurrencyConverter(주소)` | 실행할 때 ECB에서 받은 환율 파일 | 가장 최근 영업일의 환율을 씁니다. `eurofxref.zip` 에는 하루치만 들어 있어 지난 날짜의 환율은 계산할 수 없습니다. |

`main7-2.py` 는 먼저 ECB 주소에서 최신 환율을 받습니다. 인터넷이 끊겼거나 서버가 10초 안에 응답하지 않는 등 받지 못하면 내장 데이터로 바꿔 계산합니다.
마지막 줄의 `기준일` 과 `ECB 최신 데이터` / `내장 데이터` 를 보면 어떤 환율로 계산했는지 알 수 있습니다.
지난 날짜의 환율까지 받고 싶다면 주소를 `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip` 으로 바꾸면 됩니다(파일이 더 큽니다).

## investing.com 스크래핑에 대해

- investing.com 같은 사이트는 프로그램으로 하는 자동 접속을 막을 수 있습니다. 이때는 `HTTP 403` 같은 오류가 납니다.
- 사이트 화면 구성이 바뀌면 `span[data-test=instrument-price-last]` 태그를 찾지 못합니다.
  2022년 3월에 한 번 바뀌어 코드를 고친 적이 있습니다(`main7-3.py` 맨 위 설명 참고).
- `main7-3.py` 는 실행할 때마다 사이트에 딱 한 번만 요청합니다. 반복문으로 여러 번 요청하지 마세요.
  사이트에 부담을 주고 접속이 차단될 수 있습니다. 사이트 이용약관도 확인해 주세요.

### 샘플 파일로 연습하기

`sample_eur_krw.html` 은 연습용으로 직접 만든 아주 작은 가짜 페이지입니다. 실제 investing.com 페이지가 아니며, 숫자도 예시 값입니다.
사이트가 접속을 막을 때는 이 파일로 BeautifulSoup 분석 부분을 연습할 수 있습니다.
프로젝트 폴더에서 아래 코드를 실행해 보세요.

```python
from bs4 import BeautifulSoup

with open('sample_eur_krw.html', encoding='utf-8') as f:
    content = BeautifulSoup(f.read(), 'html.parser')

containers = content.find('span', {'data-test': 'instrument-price-last'})
print(containers.text)  # 1,612.35
```

## 문제 해결

| 화면에 나온 메시지 | 원인 | 해결 방법 |
| --- | --- | --- |
| `ModuleNotFoundError: No module named 'currency_converter'` | 패키지를 설치하지 않았거나, 가상환경을 켜지 않았습니다. (`bs4`, `requests` 도 같습니다.) | 가상환경을 켜고 `pip install -r requirements.txt` 를 실행합니다. |
| `[안내] 최신 환율을 받지 못했습니다: 인터넷에 연결되어 있지 않거나, 네트워크가 ECB 서버 접속을 막고 있습니다.` | 인터넷이 끊겼거나, 학교·회사 네트워크가 ECB 사이트를 막고 있습니다. | 내장 데이터로 계산하므로 수업은 그대로 진행할 수 있습니다. 최신 환율이 필요하면 인터넷 연결을 확인합니다. |
| `[안내] 최신 환율을 받지 못했습니다: 서버가 10초 안에 응답하지 않았습니다.` | ECB 서버나 네트워크가 느립니다. | 잠시 뒤 다시 실행합니다. 그동안은 내장 데이터로 계산합니다. |
| `[안내] 최신 환율을 받지 못했습니다: 서버가 요청을 거절했습니다 (HTTP 403).` | 서버가 요청을 받아 주지 않았습니다. 괄호 안 숫자는 상황에 따라 다릅니다. | 주소가 맞는지 확인하고 잠시 뒤 다시 실행합니다. |
| `[안내] 최신 환율을 받지 못했습니다: 받은 파일이 환율 zip 파일이 아닙니다.` | 네트워크 로그인 화면 같은 다른 페이지를 받았습니다. | 브라우저에서 인터넷 로그인을 마친 뒤 다시 실행합니다. |
| `[오류] 사이트가 정상적으로 응답하지 않았습니다 (HTTP 403).` | investing.com이 자동 접속을 막았습니다. 괄호 안 숫자는 상황에 따라 다릅니다. | 반복해서 실행하지 말고, `sample_eur_krw.html` 로 분석 부분을 연습합니다. |
| `[오류] 페이지에서 환율 값을 찾지 못했습니다. 사이트 화면 구성이 바뀌었을 수 있습니다.` | 페이지에 `data-test="instrument-price-last"` 태그가 없습니다. | 브라우저 개발자 도구(F12)로 환율 숫자가 든 태그를 찾아 `find(...)` 부분을 고칩니다. |
| `[오류] 사이트가 10초 안에 응답하지 않았습니다. 잠시 뒤 다시 실행해 보세요.` | 사이트나 네트워크가 느립니다. | 잠시 뒤 한 번만 다시 실행합니다. |
| `[오류] 사이트에 연결하지 못했습니다. 인터넷 연결을 확인해 보세요.` | 인터넷이 끊겼거나, 네트워크가 사이트를 막고 있습니다. | 인터넷 연결을 확인합니다. |
