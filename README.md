# COSMAX Equity Research | 코스맥스 기업분석

화장품 ODM의 주문 증가가 현금 회수와 주주가치로 이어지는 과정을 살펴본다. 2026년 3분기 연결 공시와 회사 IR을 출발점으로 산업·지역별 사업·운전자본·해외법인·비교기업·DCF·RIM·PER을 분석했다.

**[전체 보고서 읽기](report/FINAL_REPORT.md)** · **[PDF 보고서](report/COSMAX_Research.pdf)** · **[비교기업과 가정](research/PEER_AND_ASSUMPTIONS.md)** · **[실적 및 자료 출처](data/actuals_sources.csv)** · **[모델 실행 파일](model/valuation.py)**

| 항목 | 기준 |
|---|---|
| 기업 | 코스맥스 (192820) |
| 실적 기준 | 2026.09.30 연결 분기보고서 |
| 주가 기준 | 2026.12.23 종가 351,500원 |
| 평가 시점 | 2026.12.31 추정 재무상태 |
| 투자의견·확정 목표주가 | **보류** |
| DCF / RIM / 관측 PER 참고 | 약 191,100원 / 118,100원 / 244,800원 |

DCF의 잔존가치 비중은 82.8%다. 모형은 4분기 현금수지와 자본을 임시 추정하고 비지배지분을 장부가로 대용한다. RIM은 배당과 차입금 경로가 DCF와 완전히 연결돼 있지 않다. 세 수치는 모형 한계와 함께 읽어야 한다.

## 저장소 구성

- `report/FINAL_REPORT.md`: 산업·기업·실적·전망·밸류에이션 전체 보고서
- `data/actuals_sources.csv`: 공시 수치와 링크
- `research/PEER_AND_ASSUMPTIONS.md`: 피어 선정 기준, 데이터 시점, 모델 보완 목록
- `model/valuation.py`: 표준 Python으로 재현하는 DCF·RIM·PER 시나리오
- `model/COSMAX_Valuation.xlsx`: Base 입력·현금흐름·DCF·RIM·PER 수식 모델
- `model/reconciliation.py`, `model/sensitivity.csv`: RIM·배당할인 검산과 DCF 민감도
- `.github/workflows/` 및 `scripts/`: DART 공시 감지 설정
- `model/forecast.csv`, `model/results.json`: 실행 결과

## 계산 재현

```bash
python3 model/valuation.py
```

DART 공시 감지 workflow를 포함했다. 저장소에 DART_API_KEY를 등록해야 실제 조회되며, 공시 접수번호와 링크만 기록한다. 실적·모델·목표주가는 수동 검증한다. [설정 안내](research/AUTOMATION.md). 실환경 자동 실행은 아직 확인되지 않았다.
