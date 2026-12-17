from currency_converter import CurrencyConverter

cc = CurrencyConverter()

# cc.currencies 는 순서가 없는 집합(set)이라 그대로 출력하면 읽기 어렵습니다.
# 알파벳 순서로 정렬하고, 한 줄에 10개씩 나누어 출력합니다.
currencies = sorted(cc.currencies)
latest = cc.bounds['EUR'].last_date  # 내장 데이터에서 가장 최근 날짜

# cc.bounds[통화].last_date 가 latest 보다 이르면 ECB가 더 이상 환율을 발표하지 않는 통화입니다.
stopped = [c for c in currencies if cc.bounds[c].last_date < latest]

print(f'사용할 수 있는 통화: {len(currencies)}개 (내장 데이터 기준일 {latest})')
print()
for i in range(0, len(currencies), 10):
    row = currencies[i:i + 10]
    print('  '.join(c + ('*' if c in stopped else ' ') for c in row).rstrip())

print()
print(f'* 표시 {len(stopped)}개는 ECB가 더 이상 환율을 발표하지 않는 통화입니다. (괄호 안은 마지막 날짜)')
for i in range(0, len(stopped), 4):
    print('  ' + '   '.join(f'{c} ({cc.bounds[c].last_date})' for c in stopped[i:i + 4]))
