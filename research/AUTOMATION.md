# DART 공시 감지 안내

이 workflow는 DART에서 코스맥스(192820)의 사업보고서, 반기보고서, 분기보고서, 영업잠정실적 공시를 찾아 접수번호와 원문 링크를 기록한다. 현재 검색 범위는 실행일 기준 최근 21일이며 오래 중단된 기간의 공시는 별도 확인이 필요하다. 정정공시도 공시명에 위 단어가 포함되면 감지 대상이다. 분할 페이지는 현재 첫 100건만 확인한다.

평일 한국시간 오전 8시 20분(UTC 일요일~목요일 23:20)에 실행되며 GitHub 일정상 지연될 수 있다. Actions 화면에서 수동 실행도 가능하다. workflow 파일을 main에서 수정한 직후에는 검증을 위해 push 실행도 시작한다. 새 기록이 발견될 때만 이력 파일을 commit한다. 실적 입력값, DCF·RIM·PER, 투자의견과 목표주가는 **자동 수정하지 않는다.**

## 실행에 필요한 설정

GitHub 저장소 Settings → Secrets and variables → Actions에서 OpenDART 발급 키를 `DART_API_KEY` 이름의 repository secret으로 등록해야 한다. 키가 없으면 경고를 남기고 조회 단계는 건너뛴다. 이때 workflow가 오류 없이 끝나더라도 실제 공시 조회는 수행되지 않는다. 기록이 없다는 사실만으로 새 공시가 없다고 판단하지 않는다.

저장소 Actions 사용과 workflow의 contents 쓰기 권한도 허용돼 있어야 한다. 네트워크 일시 오류는 최대 3회 재시도한다. 한도 초과, 비활성 키, 권한 부족, 수동 중단 등은 Actions 로그를 확인한다. API 키는 출력하거나 저장소에 커밋하지 않는다.

- 상태: `data/disclosure_watch.json`
- 공개 이력: `report/DISCLOSURE_UPDATE_LOG.md`
- 코드: `scripts/watch_disclosures.py`
- 로컬 모의 테스트: `python3 -m unittest discover -s scripts -p 'test_*.py'`

처음 실행 시 최근 21일에 접수된 해당 공시부터 검색한다. 종목코드를 통해 고유번호를 조회하며 유효한 고유번호는 상태 파일에 저장해 다음 실행에 재사용한다. 이 저장소에서 실환경 키를 이용한 전체 실행과 자동 커밋은 아직 확인되지 않았다.

## 검증 기록

2026년 12월 24일 [검증 실행 #1](https://github.com/tobynn/cosmax-equity-research/actions/runs/51609644910)은 작업을 시작했으나 `DART_API_KEY`가 없어 공시 조회·검증·커밋 단계가 건너뛰어졌다. 전체 작업의 성공 표시는 DART 조회 성공을 뜻하지 않는다. 키 등록 후 수동 실행해 조회 단계 결과를 다시 확인해야 한다.

2026년 12월 24일 같은 실행의 재시도에서는 DART 조회와 로그 검증이 모두 성공했다. 최근 21일 조회 범위에서 새 실적 관련 공시가 없어 새 기록은 추가되지 않았다. [실행 결과](https://github.com/tobynn/cosmax-equity-research/actions/runs/51609644910)
