# 인공지능은 최첨단 자위기구가 되어가는가?

경제데이터애널리틱스 기말 보고서(강미르)의 숫자와 그림을 다시 만들 수 있게 데이터, 코드, 원자료 대조 결과를 모아 둔 저장소입니다.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/dkfmtpdntm/ai-romance-report/blob/main/analysis.ipynb)

## 질문

사람들은 AI에게 무엇을 바라는가. 욕망(성적 이용), 사랑(연애), 위로(대화 상대) 가운데 어느 쪽이 가장 많고, 성별과 나이에 따라 어떻게 다른가.

**답:** 미국 성인 2,969명 조사(Willoughby 외, 2025)에서 연인처럼 대화하는 AI를 써 본 사람은 18.8%였고, 그 이용자 가운데 가장 많이 동의한 문항은 "AI가 사람보다 더 잘 들어준다"(43.3%)였다. 성적 흥분이 목적이라는 응답(23.0%)이나 사람보다 AI와 연애하겠다는 응답(21.1%)보다 많다.

## 실행 순서

1. 위 Colab 버튼을 누른다.
2. `런타임 → 세션 다시 시작 및 모두 실행`을 누른다.
3. 첫 셀이 이 저장소에서 CSV, 한글 폰트, 캡처 이미지를 받아 온다. 설치할 것은 없다(Colab 기본 패키지만 쓴다).
4. 끝까지 오류 없이 돌면 그림 1~4가 `figures/`에 다시 만들어지고, 7절에서 "보고서 숫자 40개 모두 일치"가 나온다.

내 컴퓨터에서 돌릴 때는 `pip install -r requirements.txt` 후 저장소 폴더에서 `analysis.ipynb`를 연다.

원논문 PDF와 CSV를 숫자 하나하나 대조하려면 논문을 따로 받은 뒤(아래 자료 1) 다음을 실행한다. 결과는 `대조한 숫자: 312개, 불일치: 0개`다.

```
python scripts/verify_willoughby.py <논문 PDF 경로>
```

## 폴더

| 폴더 | 내용 |
|---|---|
| `data/` | 분석에 쓴 데이터(CSV). 원논문 표를 옮긴 것과 보조 자료 숫자 |
| `raw/HOW_TO_GET.md` | 원자료를 받는 방법. 원논문 PDF는 저작권 때문에 넣지 않았다 |
| `analysis.ipynb` | 보고서의 모든 숫자와 그림을 만드는 노트북 |
| `scripts/verify_willoughby.py` | 원논문 PDF와 CSV를 자동으로 대조하는 스크립트 |
| `checks/` | 핵심 숫자 3개의 원논문 표 캡처(해당 줄 형광펜 표시), 한국 숫자의 KISDI 원문 그림 캡처 2장 |
| `figures/` | 노트북이 만든 그림 1~4 |
| `ai_log/` | AI 검증 일지와 AI 대화 기록 |
| `fonts/` | 그림용 한글 폰트(Noto Sans KR, OFL 라이선스) |

## 자료와 접근일

| # | 자료 | 쓴 곳 | 받은 곳 | 접근일 (재확인일) |
|---|---|---|---|---|
| 1 | Willoughby, Dover, Hakala, Carroll (2025). Artificial connections: Romantic relationship engagement with artificial intelligence in the United States. *Journal of Social and Personal Relationships*, 42(12), 3363–3387. doi:10.1177/02654075251371394. 표 1~4 | 주 자료 | 한양대 ERICA 학술정보관 | 2026.12.03 (PDF 재대조 2026.11.28) |
| 2 | 오주현 (2026.4.15). AI 포용 관점에서 본 생성형 인공지능(AI) 이용 격차: 인지, 이용, 활용. KISDI STAT Report 26-04, 정보통신정책연구원. 한국미디어패널조사 그림 7·8 | 4절, 그림 3 | [KISDI 누리집](https://www.kisdi.re.kr/report/view.do?key=m2101113025790&masterId=4333447&arrMasterId=4333447&artId=1938416) | 2026.12.03 |
| 3 | Döring, Mikhailova, Mohseni (2026). *Archives of Sexual Behavior*. doi:10.1007/s10508-025-03382-1 | 4절, 그림 4 | DOI | 2026.11.14 |
| 4 | Desbuleux, Desbuleux, Fuss (2025). *Journal of Behavioral Addictions*, 14(2), 1040–1050. doi:10.1556/2006.2025.00048 | 2·4절, 그림 4 | DOI | 2026.11.14 |
| 5 | Willoughby, Carroll, Toscano, Hakala, Morris (2026). Secret Soulmates. Wheatley Institute & Institute for Family Studies | 2절, 각주 5 | [wheatley.byu.edu](https://wheatley.byu.edu/secret-soulmates-ai-romantic-companions-and-real-life-relationships) | 2026.11.14 |
| 6 | Pew Research Center (2026.2.24). How Teens Use and View AI | 4절 | [pewresearch.org](https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/) | 2026.12.03 |
| 7 | 이찬종·김평화 (2026.8.21). 머니투데이 기사 | 1절, 각주 1 | [mt.co.kr](https://www.mt.co.kr/tech/2026/08/21/2026081710154624646) | 2026.11.14 |
| 8 | 언론 조사 모음표(10주차 과제). Censuswide(아일랜드), Talker Research(미국) | 그림 4 | 각 조사 보도자료 | 10주차 모음표 참고 |
| 9 | Ng, Wan, Lee, Garnelo-Gomez, Lau (2026). I love you, my AI companion! Do you? Perspectives from triangular theory of love and attachment theory. *Internet Research*, 36(3), 905–925. doi:10.1108/INTR-11-2024-1783 | 2절 (위로·사랑·욕망 구분의 이론 근거, 숫자는 쓰지 않음) | DOI | 2026.12.03 |

접근일은 최종 보고서 참고문헌에 적힌 조회일이다. 처음 쓴 보고서에는 자료 1·2·6·9의 주소와 조회일이 없었다. 2026.12.03에 원 페이지를 다시 열어 확인하고, 최종 보고서 참고문헌에 주소(DOI)와 그날을 조회일로 넣었다. KISDI 항목은 '정보통신정책연구원 (2026). KISDI STAT Report 26-04.'만 있던 것을 저자·제목까지 채웠고, Ng 항목은 빠져 있던 부제목을 채웠다. 자료 1은 DOI 페이지에서 서지정보(42권 12호, 3363–3387쪽)를, 자료 6은 본문에서 16%·12%를, 방법론 페이지에서 응답자 1,458명을 확인했다. 자료 2는 상세 페이지에서 권호(26-04)·저자·발행일을 확인하고, 원문 PDF(보안문자 확인 후 다운로드)에서 그림 7·8의 숫자를 다시 대조했다. 받는 방법은 [raw/HOW_TO_GET.md](raw/HOW_TO_GET.md)에 자세히 적었다.

## 핵심 숫자 → 노트북 → 원자료

노트북 7절은 보고서 숫자 40개를 모두 다시 계산해 보고서 값과 같은지 확인한다. 아래는 그중 핵심 숫자다.

| 보고서 숫자 | 뜻 | 노트북 | 데이터 파일 (행) | 원자료 위치 |
|---|---|---|---|---|
| **43.3%** | AI가 사람보다 더 잘 들어준다 (이용자 중) | 2절 그림 1, 7절 | `willoughby2025_table2.csv` (T2_listener) | 표 2, 3375쪽 |
| 18.8% | 연인처럼 대화하는 AI를 써 봤다 (전체) | 2절, 7절 | `willoughby2025_table1.csv` (T1_chat) | 표 1, 3373쪽 |
| 23.0% | 성적 흥분 때문에 AI와 대화한다 | 2절 그림 1, 7절 | `willoughby2025_table2.csv` (T2_chat_arousal) | 표 2, 3375쪽 |
| 21.1% | 사람과 연애하느니 AI와 소통하겠다 | 2절 그림 1, 7절 | `willoughby2025_table2.csv` (T2_rather_ai) | 표 2, 3375쪽 |
| 42.3% | AI가 사람보다 대화하기 쉽다 | 2절 그림 1, 7절 | `willoughby2025_table2.csv` (T2_easier) | 표 2, 3375쪽 |
| 29.2% | 월 1회 이상 성적인 대화 (12.9 + 16.3) | 2절 그림 1, 7절 | `willoughby2025_table2.csv` (T2_sexconv) | 표 2, 3376쪽 |
| 1.8배 | 성적 흥분 목적 남녀 비 (30.2 ÷ 16.5) | 3절 그림 2, 7절 | `willoughby2025_table2.csv` (T2_chat_arousal) | 표 2, 3375쪽 |
| 2.13배 | 써 본 비율 18~29세 ÷ 30세 이상 (26.0 ÷ 12.2) | 3절 그림 2, 7절 | `willoughby2025_table1.csv` (T1_chat) | 표 1, 3373쪽 |
| 1.29 | 애인이 있으면 AI 연애 챗봇을 쓸 승산 | 4절, 7절 | `willoughby2025_table3_4.csv` (표 3) | 표 3, 3378쪽 |
| 4.2% | 한국: 생성형 AI를 주로 대화에 씀 (2025) | 5절 그림 3, 7절 | `kisdi_mediapanel_ai_purpose.csv` | KISDI 26-04 그림 7 |
| 10.5% | 한국 19세 이하 | 5절 그림 3, 7절 | `kisdi_mediapanel_ai_purpose.csv` | KISDI 26-04 그림 8 |
| 2.66배, 4.6배 | 독일 조사 남녀 비 | 6절 그림 4, 7절 | `other_surveys_by_group.csv` (D26, B25) | Döring 2026, Desbuleux 2025 |

## 보완 점검 3개 (노트북 8절)

기준연도·기간·지역·지표 가운데 **지표**(8-1, 8-2)와 **지역**(8-3)을 바꿨다. 주 자료가 한 시점 조사이고 KISDI도 연도별 값이 전체 이용자 두 해뿐이라, 기준연도와 기간은 바꿔서 다시 잴 수 없었다.

| 점검 | 바꾼 것 | 결과 | 결론 유지? |
|---|---|---|---|
| 8-1. [지표] 욕망 기준 바꾸기 | '욕망'을 주 1회 이상 → 성적 흥분 목적 → 월 1회 이상 → 본문 33% → 1년 1~2회라도 로 넓혀 가며 위로(43.3%)와 비교 | 전체로는 다섯 기준 모두 위로가 더 높다. 가장 넓은 기준에서는 42.5%로 차이가 0.8%p. 남성만 보면 이 기준에서 욕망(51.0%)이 위로(47.8%)보다 높다 | 대체로 유지. '가끔 한 번이라도'까지 넣으면 거의 같아짐 |
| 8-2. [지표] 성별 격차 지표 바꾸기 | 남녀 비(배수) 대신 φ(원논문 효과크기), 승산비, %p 차이로 위로·욕망 문항의 격차 비교 | φ로는 욕망 문항이 모두 더 크다. 승산비와 %p로는 '주 1회 이상 성적인 대화'의 격차가 위로 문항보다 작다 | 부분 유지. 동기를 묻는 문항에서는 확실하고, 빈도 문항에서는 약함 |
| 8-3. [지역] 미국만, 유럽만 | '질문이 성적일수록 남녀 비가 크다'(4절, 그림 4)를 미국만, 유럽만 따로 다시 비교. 미국은 원논문 표 1의 성적 문항 3개를 더함 | 평균으로는 모든 경우 성적 문항이 더 크다. 같은 원논문 안(미국)에서는 연애 1.30배 < 성적 1.76~2.38배, 유럽만 봐도 1.86배 < 2.66·4.64배. 미국에서 언론 조사까지 섞으면 '플러팅' 1.88배가 'AI와 대화하며 자위' 1.76배보다 크다 | 대체로 유지. 같은 조사 안 비교가 가장 튼튼하고, 나라를 섞은 그림 4는 방향만 보여 줌 |

## 원자료 대조 (노트북 9절, `checks/`)

**원논문 표 3건**

| 숫자 | 캡처 | 원논문 위치 |
|---|---|---|
| 18.8% | [checks/table1_18.8.png](checks/table1_18.8.png) | 표 1, 3373쪽 'Chatted with AI system that simulates a romantic partner' |
| 43.3% | [checks/table2_43.3.png](checks/table2_43.3.png) | 표 2, 3375쪽 'AI programs are better listeners than real people' |
| 1.29 | [checks/table3_1.29.png](checks/table3_1.29.png) | 표 3, 3378쪽 'Relationship status' (AI chatting 열) |

**기관 자료 2건 (KISDI 한국미디어패널조사)**

| 숫자 | 캡처 | 기관 원문 위치 |
|---|---|---|
| 1.3% → 4.2% | [checks/kisdi_fig7_4.2.png](checks/kisdi_fig7_4.2.png) | KISDI STAT Report 26-04, 6쪽 그림 7 '생성형 AI 이용 목적'의 '일상적 대화' (2024년·2025년) |
| 10.5% | [checks/kisdi_fig8_10.5.png](checks/kisdi_fig8_10.5.png) | 같은 보고서 6쪽 그림 8 '연령대별 생성형 AI 이용 목적'의 19세 이하 '일상적 대화' (맨 위 칸) |

KISDI 캡처는 공공누리 제4유형(변경금지)이라 표시를 덧붙이지 않고 원문 그대로 잘라 넣었다.

이 세 개 말고도 원논문 표 1~4의 숫자 312개를 `scripts/verify_willoughby.py`로 PDF와 대조했고 불일치는 0개다. 범위 점검에서 원논문 오기 두 곳을 찾아 노트북에 적었다: 표 1의 52.7%(전체 값이 남녀 값보다 큼), 성적 흥분 목적 대화의 본문 33%와 표 23.0%.

## 보조 자료 숫자의 원문 재대조 (2026.12.03)

`data/` CSV의 `checked_against_original` 열에 결과를 적었다. 원논문(자료 1)을 뺀 보조 자료 숫자를 2026.12.03에 원문을 다시 열어 하나씩 대조했다.

| 자료 | 대조한 숫자 | 원문 위치 | 결과 |
|---|---|---|---|
| Döring 외 (2026) | 남 20.5%, 여 7.7%, 18~39세 33.6%, 40~59세 5.9% | 오픈액세스 본문 (Results, 연령 구간 정의는 Method) | 일치 |
| Desbuleux 외 (2025) | 전체 3.9%, 남 6.5%, 여 1.4% | 표 2 'Sex doll/robot' 행 (PMC12231451) | 일치 |
| Secret Soulmates (2026) | 15%, 68%, 50%, 69%, 2,431명, 요약 20~30%와 본문 34% | 전체 보고서 PDF: 요약 5~6쪽(15%, 20~30%, 68%, 50%, 69%), 방법 13쪽(2,431명, 연애 중인 18~30세), 본문 15쪽(15%, 34%) | 숫자 일치. 69%의 뜻은 고침(아래) |
| Pew (2026) | 16%, 12%, 1,458명, 남녀 10대의 이용률·용도 비슷 | 본문, Methodology, Demographic differences 장 | 일치 |
| 머니투데이 (2026.8.21) | 제타 20억 800만 회, 챗GPT 18억 1,700만 회, 와이즈앱·리테일 '지난달' | 기사 본문 마지막 문단 | 일치 |
| Censuswide (S06) | 남 13%, 여 7% (아일랜드 성인 1,001명) | Think Business 2025.8.7 | 일치 |
| Talker Research (S09) | 남 15%, 여 8% | Talker Research 발표와 보도 | 일치 |
| KISDI 26-04 | 1.3%, 4.2%와 연령별 6개(10.5, 1.5, 3.2, 5.1, 4.0, 4.5) | 원문 PDF 6쪽 그림 7, 그림 8 | 숫자 일치. 출처 그림 번호는 고침(아래) |

- **고친 것:** Secret Soulmates의 69%는 원문이 "애인이 자신의 AI 연인 이용을 **전부(full extent)** 알지 않는 것이 중요하다"인데, 보고서 각주 5에 "애인이 AI 이용 사실을 끝까지 몰랐으면 좋겠다"로 옮겨 뜻이 달라져 있었다. 보고서 각주와 `cited_numbers.csv`의 설명을 원문 뜻으로 고쳤다.
- **각주 3의 Secret Soulmates 요약·본문 차이:** 전체 보고서 PDF에서 요약(5쪽)은 '시험해 본 적 있다'를 20~30%로, 본문(15쪽)은 34%로 적은 것을 다시 확인했다.
- **KISDI 그림 번호:** 연령별 값은 그림 9가 아니라 그림 8(연령대별 생성형 AI 이용 목적)에 있다. 그림 9는 경제활동 상태별 그림이다. CSV와 노트북, 이 문서의 출처 표기를 그림 8로 고쳤다. 숫자는 그대로다.
- **KISDI 2024년 값의 한계:** 그림 7의 주에 따르면 2024년 '일상적 대화' 응답자는 15명뿐이다(2024년 이용자 1,190명, 2025년 2,657명). 보고서의 '1년 사이 세 배'는 이 작은 표본에서 나온 비교라 크기를 그대로 믿기는 어렵다. 최종 보고서는 그림 3 출처 줄에 "2024년 ‘일상적인 대화’ 응답자는 15명으로 적다"를 적었다.
- **'10건 중 8건':** 10주차 언론 조사 모음표 10건 중 S05(33%)와 S08(4%)은 연애 경험률이 아니라 이용 목적을 물은 문항이라 뺐다(같은 11.13 기록).

## AI 활용

[ai_log/AI_검증일지.md](ai_log/AI_검증일지.md)에 AI에게 맡긴 일, AI 제안을 버리거나 고친 사례, 대화 기록 위치를 적었다.
