# 사용자 시나리오

1. 바쁜 취준생(p01)이 3분 안에 가입하고 첫 학습 계획을 생성한다.
2. 기술 공포증 50대(p03)가 안내를 따라 가입을 완료한다.
3. 충동적 Z세대(p04)가 랜딩 페이지를 보고 3초 안에 가입 여부를 결정한다.
4. 접근성 사용자(p06)가 스크린리더로 가입 폼을 입력한다.

각 시나리오는 랜딩 → 가입 → 첫 학습 계획 생성 흐름(`visit → signup_started → signup_completed → feature_used`)에 대응한다. 가입 단계의 입력 필드 수를 Feature Flag(`short_onboarding`)로 A(5개) / B(2개)로 나누어 비교했다.

## LLM 코드 생성/평가 기록

### 1. 시나리오 기반 코드 생성
- 사용 LLM: Claude
- 시나리오 → 코드 매핑

| 시나리오 | 생성된 코드 |
|---|---|
| 랜딩 방문 | `app/app.py`의 `/`, `app/templates/index.html` |
| 가입 (A: 5필드 / B: 2필드) | `app/app.py`의 `/signup`, `app/templates/signup.html`, `app/flags.py` |
| 첫 학습 계획 생성 | `app/app.py`의 `/use-feature`, `app/templates/dashboard.html` |
| 행동 추적 | `app/tracker.py` → `data/events/events.jsonl` |
| 지표 계산 | `analysis/report.py` (가입 완료율, z-검정) |

- MVP는 실제 AI 계획 생성 없이 기능 사용 의향을 측정하는 Fake Door 방식이다.

### 2. 페르소나 기반 평가 (10명)
- 평가 LLM: Gemini (`gemini-3.5-flash-lite`), 실행 스크립트 `personas/run_feedback.py`
- 페르소나 정의: `personas/personas.yaml` (직업, 성향, 기술 수준, 가격 민감도, 접근성 요구 등이 서로 다른 10명)
- 입력: `docs/01-hypothesis.md`(서비스/가설) + 이 문서의 시나리오
- 출력: `data/feedback/p01.json ~ p10.json` (사용성 점수, 재사용 의사, 불만, 호평, 제안, 코멘트)
- 요약: [docs/04-persona-feedback-summary.md](04-persona-feedback-summary.md)

### 3. 평가 결과
- 평균 사용성 점수: 3.1 / 5 (10명)

### 4. 평가 결과의 코드/실험 반영
- 가입 절차의 입력 부담에 대한 불만이 반복되어 "온보딩 단축" 가설을 A/B 실험 대상으로 선정했다.

### 5. 한계
- 페르소나 평가는 LLM이 서비스 설명과 시나리오 **문서**를 읽고 생성했으며, 실제 앱을 조작한 결과가 아니다.
- LLM 피드백은 실제 사용자 반응을 대체하지 못하므로 가설 수립용 참고 자료로만 사용했고, 최종 판단은 A/B 실험 데이터로 했다.