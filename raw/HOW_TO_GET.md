# 원자료 받는 방법

논문 PDF는 저작권이 있어서 이 저장소에 넣지 않았다. 아래 방법으로 받을 수 있다. 분석에 쓴 숫자는 모두 `data/` 폴더의 CSV에 옮겨 두었다.

## 1. Willoughby et al. (2025) — 주 자료

- Willoughby, B. J., Dover, C. R., Hakala, R. M., & Carroll, J. S. (2025). Artificial connections: Romantic relationship engagement with artificial intelligence in the United States. *Journal of Social and Personal Relationships*, 42(12), 3363–3387.
- 받는 방법: 학교 도서관(한양대 ERICA 학술정보관) 전자저널에서 논문 제목으로 검색해 PDF를 받는다(SAGE 학술지).
- 쓴 부분: 표 1(3373쪽), 표 2(3375·3376쪽), 표 3(3378쪽), 표 4(3379쪽), 본문 숫자 몇 개
- 옮긴 파일: `data/willoughby2025_table1.csv`, `data/willoughby2025_table2.csv`, `data/willoughby2025_table3_4.csv`
- 대조: PDF를 받은 뒤 `python scripts/verify_willoughby.py <PDF 경로>` → 312개 대조, 불일치 0개
- 참고: PDF 쪽수로는 11쪽(표 1), 13·14쪽(표 2), 16쪽(표 3), 17쪽(표 4)이다. 표 2는 옆으로 눕혀 인쇄되어 있다.

## 2. KISDI 한국미디어패널조사

- 오주현 (2026.4.15). AI 포용 관점에서 본 생성형 인공지능(AI) 이용 격차: 인지, 이용, 활용. KISDI STAT Report 26-04, 1–8쪽. 정보통신정책연구원.
- 받는 방법: KISDI 누리집 → KISDI 발간물 → 정기간행물 → KISDI STAT Report 목록에서 위 제목을 연다([상세 페이지](https://www.kisdi.re.kr/report/view.do?key=m2101113025790&masterId=4333447&arrMasterId=4333447&artId=1938416)). '미리보기'나 '다운로드'를 누르면 보안문자를 입력해야 PDF가 열린다.
- 이용 조건: 공공누리 제4유형(출처표시, 상업적 이용금지, 변경금지). 그래서 PDF는 이 저장소에 다시 올리지 않았다.
- 재확인: 2026.12.03 상세 페이지에서 권호·저자·발행일을 확인하고, 원문 PDF 6쪽 그림 7·8에서 숫자 8개를 대조
- 쓴 부분: 6쪽 그림 7(생성형 AI 이용 목적, 2024·2025), 6쪽 그림 8(연령대별 생성형 AI 이용 목적, 2025)
- 옮긴 파일: `data/kisdi_mediapanel_ai_purpose.csv`

## 3. Döring et al. (2026)

- Döring, N., Mikhailova, V., & Mohseni, M. R. (2026). Prevalence of AI-supported sexual activities among adults in Germany. *Archives of Sexual Behavior*.
- 받는 방법: https://doi.org/10.1007/s10508-025-03382-1
- 쓴 부분: AI와 성적인 대화 경험 남 20.5%, 여 7.7%, 18~39세 33.6%, 40~59세 5.9%
- 옮긴 파일: `data/other_surveys_by_group.csv` (D26)

## 4. Desbuleux et al. (2025)

- Desbuleux, J. C., Desbuleux, J. F. M., & Fuss, J. (2025). *Journal of Behavioral Addictions*, 14(2), 1040–1050.
- 받는 방법: https://doi.org/10.1556/2006.2025.00048
- 쓴 부분: 섹스돌·섹스로봇 사용 경험 전체 3.9%, 남 6.5%, 여 1.4%
- 옮긴 파일: `data/other_surveys_by_group.csv` (B25), `data/cited_numbers.csv` (desb_overall)

## 5. Secret Soulmates (2026)

- Willoughby, B. J., Carroll, J. S., Toscano, M., Hakala, R., & Morris, K. (2026). Wheatley Institute & Institute for Family Studies.
- 받는 방법: https://wheatley.byu.edu/secret-soulmates-ai-romantic-companions-and-real-life-relationships 에서 'Read the full report'를 눌러 PDF(33쪽)를 받는다.
- 재확인: 2026.12.03 전체 보고서 PDF에서 5~6쪽(요약), 13쪽(표본 2,431명), 15쪽(15%, 34%) 확인
- 쓴 부분: 15%, 68%, 2,431명, 50%, 69%
- 옮긴 파일: `data/cited_numbers.csv` (ss_*)

## 6. Pew Research Center (2026)

- Pew Research Center (2026.2.24). How Teens Use and View AI.
- 받는 방법: https://www.pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/ (응답자 수는 같은 날짜의 Methodology 페이지)
- 재확인: 2026.12.03 본문에서 16%·12%, 방법론에서 1,458명 확인
- 쓴 부분: 응답자 1,458명, 가벼운 대화 16%, 정서적 지지 12%
- 옮긴 파일: `data/cited_numbers.csv` (pew_*)

## 7. 머니투데이 기사

- 이찬종·김평화 (2026.8.21). 청소년 즐겨하는 AI 채팅앱, 선정성 민원 쏟아지는데…정부 조사 '0건'.
- 받는 방법: https://www.mt.co.kr/tech/2026/08/21/2026081710154624646
- 쓴 부분: 제타 월간 실행 20.08억 회, 챗GPT 18.17억 회 (와이즈앱·리테일 집계)
- 옮긴 파일: `data/cited_numbers.csv` (zeta_runs, chatgpt_runs)

## 8. 언론 조사 (10주차 모음표)

- Censuswide(아일랜드 성인 1,001명): AI와의 연애 관계 남 13%, 여 7%
- Talker Research(미국): AI와의 플러팅 남 15%, 여 8%
- 받는 방법: 각 조사 보도자료. 10주차 과제에서 언론 조사 10건을 모은 표(`ai_romance_by_group.csv`)에서 8건을 썼고, 그중 그림 4에 두 건이 들어갔다.
- 옮긴 파일: `data/other_surveys_by_group.csv` (S06, S09)
