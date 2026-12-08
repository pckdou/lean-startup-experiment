# Lean Startup Experiment (13주차)

AI 학습 플래너의 **온보딩 단축 가설**을 Feature Flag 기반 A/B 테스트로 검증한 Lean Startup 실험 저장소입니다.

- 최종 결정: **판단 보류 후 재검증 (Persevere 방향)** → [결정 기록](docs/decisions/pivot-or-persevere.md)

## 1. 과제 수행 범위

| 항목 | 수행 여부 | 위치 |
|---|---|---|
| 사용자 시나리오 기반 코드 생성/평가 | ✅ | `docs/03-user-scenarios.md`, `app/` |
| LLM 페르소나 10명 피드백 수집 | ✅ | `personas/`, `data/feedback/` |
| Feature Flag 기반 A/B 테스트 운영 | ✅ (표본 부족, 5절 참고) | `flags.json`, `app/`, `data/events/` |
| 핵심 지표 변화 측정 | ✅ | `analysis/report.py`, `docs/reports/` |
| Pivot/Persevere 결정 문서화 | ✅ | `docs/decisions/` |

## 2. 서비스와 가설

- **서비스**: 시험 일정을 입력하면 AI가 학습 계획을 만들어 주는 학습 플래너 (MVP는 핵심 기능 체험 흐름만 구현한 Fake Door 방식)
- **대상 고객**: 시험기간 대학생
- **문제**: 학습 계획을 세우다 포기하거나, 가입 절차가 길어 이탈한다
- **가설**: 온보딩을 5단계에서 2단계로 줄이면 가입 완료율이 15%p 이상 오른다
- **핵심 지표**: 가입 완료율 = `signup_completed` / `visit`
- **보조 지표**: 첫 기능 사용률(`feature_used`)
- **성공 기준**: B안 완료율이 A안보다 +15%p 이상, 각 그룹 n≥30

자세한 내용: [가설](docs/01-hypothesis.md) / [실험 설계](docs/02-experiment-design.md)

## 3. 실험 설계

- **Feature Flag**: `short_onboarding` (`flags.json`, 50:50 롤아웃)
- **A(대조군)**: 가입 입력 필드 5개
- **B(실험군)**: 가입 입력 필드 2개
- **그룹 배정**: user_id를 SHA-256 해시한 값으로 고정 배정 (같은 사용자는 항상 같은 그룹)
- **이벤트**: `visit`, `signup_started`, `signup_completed`, `feature_used` (`data/events/events.jsonl`)
- **모집 방법**: (예: 같은 수업 단톡방, 지인 등에 공개 링크 공유. ngrok으로 로컬 서버를 외부에 공개)
- **통계 검정**: 두 비율 차이 z-검정 (|z| > 1.96이면 유의)
- **제외 데이터**: `test_` 접두사 user_id는 개발자 확인용이라 리포트에서 제외

## 4. LLM 사용 내역

| 용도 | LLM | 산출물 |
|---|---|---|
| 앱/스크립트 코드 생성 | Claude | `app/`, `analysis/`, `personas/` |
| 페르소나 10명 피드백 생성 | Gemini (`gemini-3.5-flash-lite`) | `data/feedback/p01~p10.json` |

## 5. 실험 결과

| 그룹 | 방문자 | 가입 완료 | 가입 완료율 | 첫 기능 사용률 |
|---|---|---|---|---|
| A (5단계) | 4 | 3 | 75.0% | 75.0% (3명) |
| B (2단계) | 7 | 7 | 100.0% | 100.0% (7명) |

- 가입 완료율 차이(B-A): **+25.0%p**
- z값: **1.39** (|z| ≤ 1.96, 통계적으로 유의하지 않음)
- 성공 기준 달성 여부: **미달성** (차이는 +15%p를 넘었지만 각 그룹 n≥30 조건과 유의성을 충족하지 못함)
- 주간 리포트: [docs/reports/](docs/reports/)

> **해석 주의**: B안이 가설과 같은 방향이지만, 이 차이는 사실상 A그룹 1명(가입 미완료)에서 나온 것입니다. A그룹에서 1명만 더 완료했어도 두 그룹 모두 100%가 되어 차이가 사라집니다. 표본이 작아 **가설의 지지도 기각도 아니며**, 방향성만 확인했습니다.

> **데이터 출처**: 결과는 (실제 사용자 N명 기준 / 시뮬레이션 N명 포함)입니다. `sim_` 접두사의 user_id는 시뮬레이션 데이터입니다.

## 6. Pivot / Persevere 결정

- **결정**: 판단 보류, 표본을 늘려 재검증 (Persevere 방향)
- **근거**: B안이 +25%p로 가설 방향과 일치하고, 페르소나 피드백에서도 (입력 부담 관련 불만 등 확인 후 작성)이 나왔다. 그러나 n=4 vs 7로 성공 기준에 크게 미달해 Pivot이나 확정적 Persevere를 결정할 근거가 부족하다.
- **다음 실험**: 모집 채널을 넓혀 각 그룹 30명 이상 확보 후 동일 가설 재검증, 이후 가입 후 첫 기능 사용 단계 개선 실험

전체 기록: [docs/decisions/pivot-or-persevere.md](docs/decisions/pivot-or-persevere.md)

## 7. 한계

- **표본이 매우 작음**: 방문자 총 11명(A 4, B 7)으로 통계적 결론을 내릴 수 없음
- **비현실적으로 높은 완료율**: B안 가입 완료율과 기능 사용률이 100%로, 지인 위주 모집에 따른 선택 편향 가능성이 큼
- **서버 중단 기간**: 로컬 PC와 ngrok으로 운영해 오프라인 기간 방문은 기록되지 않음
- LLM 페르소나 피드백은 실제 사용자 반응을 대체하지 못함

## 8. 저장소 구조

```
├── app/                  # Flask MVP + Feature Flag
├── personas/             # 페르소나 정의, 피드백 생성 스크립트
├── data/
│   ├── feedback/         # 페르소나 10명 피드백 (JSON)
│   └── events/           # A/B 이벤트 로그 (JSONL)
├── analysis/report.py    # 지표 계산 / 리포트 생성
├── docs/                 # 가설, 실험 설계, 시나리오, 리포트, 결정 기록
├── flags.json            # Feature Flag 설정
└── requirements.txt
```

## 9. 실행 방법

```bash
python -m venv .venv
source .venv/Scripts/activate        # Windows Git Bash (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
cp .env.example .env                 # GEMINI_API_KEY, GEMINI_MODEL 입력

python -m app.app                    # http://localhost:5000
python personas/run_feedback.py      # 페르소나 피드백 생성
python analysis/report.py            # 지표 리포트 생성
```

API 키는 `.env`에만 보관하며 저장소에 커밋하지 않습니다.