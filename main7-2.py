import socket
import sys
import zipfile

from currency_converter import CurrencyConverter

# ECB(유럽중앙은행)가 매일 발표하는 최신 환율 파일 주소입니다. (http 대신 https 사용)
ECB_URL = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref.zip'

# 서버가 10초 안에 답하지 않으면 계속 기다리지 않고 포기합니다.
socket.setdefaulttimeout(10)


def explain(error):  # 최신 환율을 받지 못한 이유를 한국어로 바꿔 주는 함수
    reason = getattr(error, 'reason', error)
    if isinstance(error, TimeoutError) or isinstance(reason, TimeoutError):
        return '서버가 10초 안에 응답하지 않았습니다'
    if isinstance(error, zipfile.BadZipFile):
        return '받은 파일이 환율 zip 파일이 아닙니다'
    if getattr(error, 'code', None):
        return f'서버가 요청을 거절했습니다 (HTTP {error.code})'
    return '인터넷에 연결되어 있지 않거나, 네트워크가 ECB 서버 접속을 막고 있습니다'


try:
    cc = CurrencyConverter(ECB_URL) # 최신 환율 정보로 업데이트하기
    source = 'ECB 최신 데이터'
except (OSError, zipfile.BadZipFile) as error:  # URLError·시간 초과도 OSError의 한 종류입니다
    print(f'[안내] 최신 환율을 받지 못했습니다: {explain(error)}.', file=sys.stderr)
    print('[안내] 라이브러리에 들어 있는 환율 데이터로 대신 계산합니다.', file=sys.stderr)
    cc = CurrencyConverter()  # 주소 없이 만들면 설치할 때 함께 받은 내장 데이터를 씁니다
    source = '내장 데이터'

# 두 통화 모두 환율이 있는 가장 최근 날짜를 기준일로 씁니다.
date = min(cc.bounds['USD'].last_date, cc.bounds['KRW'].last_date)
krw = cc.convert(1, 'USD', 'KRW', date=date) # 1달러를 원화로 변경할 때 금액 출력하기
print(f'1 USD = {krw:,.2f} KRW (기준일 {date}, {source})')
