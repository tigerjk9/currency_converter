"""
man7-3.py
2022.03.16 수정사항
1. https://kr.investing.com 사이트의 개편됨 기존의 코드 동작안됨
2. containers = content.find('span', {'data-test': 'instrument-price-last'}) 로 코드 변경
"""

import sys

import requests
from bs4 import BeautifulSoup

def get_exchange_rate(target1, target2):  # 환율비를 가져오는 함수 만들기
    headers = { # 헤더를 추가하여 가져오기/ 로봇 접속한 것처럼 보이지 않기
        'User-Agent': 'Mozilla/5.0',
        'Content-Type': 'text/html; charset=utf-8'
    }

    # 사이트에는 실행할 때마다 딱 한 번만 요청합니다. 10초 안에 응답이 없으면 기다리지 않습니다.
    try:
        response = requests.get("https://kr.investing.com/currencies/{}-{}".format(target1, target2), headers=headers, timeout=10)
    except requests.exceptions.Timeout:
        print('[오류] 사이트가 10초 안에 응답하지 않았습니다. 잠시 뒤 다시 실행해 보세요.', file=sys.stderr)
        return None
    except requests.exceptions.RequestException:
        print('[오류] 사이트에 연결하지 못했습니다. 인터넷 연결을 확인해 보세요.', file=sys.stderr)
        return None

    if response.status_code != 200:  # 200 = 정상 응답
        print(f'[오류] 사이트가 정상적으로 응답하지 않았습니다 (HTTP {response.status_code}).', file=sys.stderr)
        print('       investing.com은 프로그램으로 하는 자동 접속을 막을 수 있습니다(403 등).', file=sys.stderr)
        print('       README의 "샘플 파일로 연습하기"를 참고해 주세요.', file=sys.stderr)
        return None

    content = BeautifulSoup(response.content, 'html.parser')
    containers = content.find('span', {'data-test': 'instrument-price-last'})
    if containers is None:  # 찾는 태그가 없으면 None 이 됩니다
        print('[오류] 페이지에서 환율 값을 찾지 못했습니다. 사이트 화면 구성이 바뀌었을 수 있습니다.', file=sys.stderr)
        print('       브라우저 개발자 도구(F12)로 환율 숫자가 든 태그를 다시 확인해 주세요.', file=sys.stderr)
        return None

    print(containers.text)
    return containers.text


if __name__ == '__main__':
    if get_exchange_rate('eur', 'krw') is None:
        sys.exit(1)
