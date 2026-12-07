# -*- coding: utf-8 -*-
"""4장 지시문에 나오는 실습 파일을 만든다. 모두 연습용으로 지어낸 가상 자료다.
실행: python src/make_practice.py <만들 폴더(AI_실습)>
한글(HWP) 파일은 한컴오피스 자동화로 만든다.
"""
import os, sys, pathlib

ROOT = pathlib.Path(sys.argv[1]).resolve()
W = ROOT / "01.업무"
NOTE = "※ 이 파일은 AI 실습용으로 지어낸 가상 자료입니다. 실제 회사 문서가 아닙니다."


def put(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip("\n") + "\n", encoding="utf-8-sig", newline="\r\n")


# ---------------------------------------------------------------- 메모·노트
put("01.업무/03.회의/01.주간회의/99.메모/주간회의 메모_270113.txt", f"""
{NOTE}

AX/IT팀 주간 회의 메모 (1/13 수, 14시, 3층 소회의실)
참석: 팀장님, 김 선임, 박 선임, 나

- 계산서 양식 얘기부터 나옴. 기계 쪽에서 계산서 양식이 팀마다 달라서 통일해 달라는 요청이 왔다고 함
  -> 일단 기계 분야 양식이 몇 종류인지 목록부터. 박 선임이 맡기로
  -> 언제까지인지는 말 안 함
- 회의록 도구. 팀장님: 한 달쯤 써 보자. 두 팀 정도
  김 선임: 녹음하려면 동의 받는 절차가 먼저 있어야 함
  팀장님: 그럼 일단 녹음 말고 메모로 시작. 동의 문구는 만들어 두자
  -> 대상 팀 섭외는 김 선임, 이번 주 금요일까지
  -> 동의 문구 초안은 내가. 다음 주 초까지
  -> 1/20(수)부터 시작하는 걸로
- 보안 담당과 먼저 얘기할 것 (누가 할지는 안 정함)
- 신입 교육: 1월 넷째 주에 현업 부서 견학 넣기로. 어느 부서인지는 다음에
- 시범 운영 끝나고 뭘로 평가할지는 다음 회의 때 다시
""")

put("01.업무/05.조사/01.회의록 AI/99.참고/사내 현황 메모_270114.txt", f"""
{NOTE}

사내 회의록 현황 (1/14 김 선임님께 여쭤본 것)

- 회의록은 팀마다 담당자가 손으로 정리함. 양식은 팀별로 조금씩 다름
- 회의가 많은 팀은 주 5회 이상, 적은 팀은 주 1~2회
- 회의록 한 건 정리에 걸리는 시간: 사람마다 다름. 재 본 적은 없다고 하심
- 녹음: 지금은 따로 기준이 없음. 발주처 회의는 녹음하지 않는 것이 관례
- 허용된 AI 도구: 확인 중이라고 하심. 보안 담당께 여쭤봐야 함
- 팀장님 생각: 녹음 없이 메모를 양식으로 정리하는 것부터 해 보자
""")

put("01.업무/05.조사/01.회의록 AI/research_notes/01_방식.md", f"""
# 01. 회의록 작성에 AI를 쓰는 방식

{NOTE} 딥리서치 결과가 이런 모양으로 저장된다는 것을 보여 주는 견본입니다.

| 방식 | 내용 | 사람이 확인하는 곳 |
|---|---|---|
| 녹음 → 자동 요약 | 회의를 녹음해 녹취록과 요약을 받는다 | 결정 사항, 이름 |
| 메모 → 양식 정리 | 받아 적은 메모를 회사 양식으로 정리한다 | 빠진 결정 |
| 회의 도구 내장 기능 | 화상 회의 도구의 요약 기능을 쓴다 | 발언자 구분 |

## 확인하지 못한 것
- 국내 설비 설계 회사의 공개 사례
""")
put("01.업무/05.조사/01.회의록 AI/research_notes/02_문제사례.md", f"""
# 02. 도입할 때 문제 된 것

{NOTE}

- 녹음 동의 절차 없이 시작해 중단한 경우
- 말하지 않은 결정이 요약에 들어간 경우
- 발주처 정보가 외부 서비스에 올라가는 문제

## 대응으로 언급된 것
- 녹음 전 동의 문구를 읽는다
- 작성자가 메모와 대조한 뒤에만 배포한다
- 사내에서 허용한 도구만 쓴다
""")
put("01.업무/05.조사/01.회의록 AI/research_notes/03_효과수치.md", f"""
# 03. 효과를 숫자로 밝힌 자료

{NOTE}

- 작성 시간 절감 비율: (확인 필요)
  - 공개된 자료가 대부분 도구 판매사의 발표라 그대로 쓰기 어렵다
- 사내 수치: 없음. 시범 운영에서 직접 재야 한다
""")

# ---------------------------------------------------------------- 지시문
P = r"D:\AI_실습\01.업무"
PROMPTS = {
"01_회의록 쓰기": f"""#요구사항
 1. 오늘 오후에 AX/IT팀 주간 회의를 했고 내가 회의록을 써야 해
  - 회의명 : AX/IT팀 주간 회의
  - 일시 및 장소 : 2027. 1. 13(수) 14:00~14:50, 3층 소회의실
  - 참석 : 팀장, 선임 2명, 나 (4명)
 2. 회의록 양식은 지난주 회의록을 그대로 쓰면 돼
  - {P}\\03.회의\\01.주간회의\\(회의록) AX_IT팀 주간 회의_270106.hwp
 3. 회의 내용은 내가 받아 적은 메모가 있어
  - {P}\\03.회의\\01.주간회의\\99.메모\\주간회의 메모_270113.txt
    ㆍ메모는 말한 순서대로 적은 거라 안건 순서와 다를 수 있어
 4. 위 양식 그대로 회의록을 작성해줘
  - 안건별 논의 요지 (안건마다 3줄 이내)
  - 결정 사항 (번호 목록)
  - 할 일 : 무엇을 / 담당 / 기한 표로
  - 다음 회의로 넘긴 것
 5. 작성할 때 지켜줘
  - 메모에 있는 내용만 쓰고, 없는 내용은 지어내지 말고 "(확인 필요)"로 남겨줘
  - 제목, 항목 순서, 번호 기호, 문장 끝말, 폰트와 줄간은 양식 그대로
  - 다 쓰고 나서 메모와 다르게 쓴 곳이 있으면 따로 알려줘
""",
"02_회의록 검사": """#요구사항
 1. 방금 작성한 회의록을 돌리기 전에 검사하고 싶어
 2. 원래 메모(주간회의 메모_270113.txt)와 한 줄씩 견줘서 아래를 표로 보여줘
  - 메모에 없는데 회의록에 들어간 내용
  - 메모에 있는데 회의록에서 빠진 결정이나 할 일
  - 이름, 직함, 날짜, 숫자가 메모와 다른 곳
 3. 고치지는 말고 표만 보여줘. 내가 보고 정할게
""",
"03_딥리서치": f"""#요구사항
 1. 팀장님이 설계 회사에서 회의록 작성에 AI를 쓰는 사례를 조사해서 보고하라고 하셨어
  - 보고는 다음 주 화요일, 한글 한 장 보고서로 드릴 예정이야
 2. 내가 지금까지 아는 건 아래 정도야
  - 사내에서는 아직 손으로 정리하고 있고, 회의가 많은 팀은 주 5회 이상이야
  - 녹음에 대한 사내 기준은 아직 모르겠어
 3. 아래 내용을 딥리서치 해줘
  - 국내외 설계·엔지니어링 회사가 회의록 작성에 AI를 쓰는 방식
    ㆍ쓰는 도구 유형, 녹음 여부, 사람이 확인하는 단계
  - 도입할 때 문제 된 것
    ㆍ보안, 녹음 동의, 틀린 내용이 들어간 사례
  - 효과를 숫자로 밝힌 자료가 있는지
 4. 정리할 때 지켜줘
  - 수치는 공신력 있는 출처를 찾아 넣고 출처(기관, 연도)를 표기해줘
  - 확인이 안 되는 수치는 지어내지 말고 "(확인 필요)"로 남겨줘
  - 끝에 "확인하지 못한 것"을 따로 정리해줘
  - 조사한 내용은 아래 폴더에 주제별 노트로 저장해줘
    ㆍ{P}\\05.조사\\01.회의록 AI\\research_notes_내가 한 것\\
""",
"04_한글 양식에 채우기": f"""#요구사항
 1. 회의록 작성 AI 시범 운영 계획을 팀장님께 보고드리려고 해
  - 읽으시고 시범 운영을 할지 말지를 정하실 거야
 2. 내용은 아래와 같이 준비했어
  - 사례는 딥리서치로 조사해서 노트로 정리해 뒀어
    ㆍ{P}\\05.조사\\01.회의록 AI\\research_notes\\
  - 사내 현황은 선임님께 여쭤서 메모해 뒀어
    ㆍ{P}\\05.조사\\01.회의록 AI\\99.참고\\사내 현황 메모_270114.txt
 3. 보고서 양식은 아래 파일이고, 같은 양식으로 쓴 다른 보고서도 있어
  - {P}\\02.보고\\01.(양식) 검토 보고서.hwpx
  - {P}\\02.보고\\02.(참고) 검토 보고서_화상회의 도구 도입.hwp
 4. (참고) 파일을 참고해서 (양식) 파일에 내용을 작성해줘
  - 한 장으로, 첫 줄에 건의하는 내용
  - 양식의 항목(건의 / 추진 배경 / 주요 내용 / 일정 / 확인이 필요한 사항) 순서 그대로
  - 원래 양식 파일은 그대로 두고 "(보고) 회의록 작성 AI 시범 운영 계획(안)_270115.hwpx"로 저장해줘
 5. 자료 작성할 때 작성해야 하는 파일의 폰트, 줄간 및 자간 등 해당 자료의 양식 그대로 작성해줘
  - 양식에 있는 항목 이름은 바꾸지 말아줘
  - 메모와 노트에 없는 숫자는 만들지 말고 "(확인 필요)"로 남겨줘
  - AI로 작성한 티를 가급적 제외해줘 (ex. 키워드와 키워드 간 연결 : · → 쉼표 등)
""",
"05_발표 자료 구성안": f"""#요구사항
 1. 시범 운영 결과를 2월 넷째 주 팀 회의에서 10분 발표하려고 해
 2. PPT를 만들기 전에 아래의 내용으로 PPT 안을 HTML로 만들어줘
  - (1장) 시범 운영 요약(목적, 한 일, 결과 한 줄)
  - (2장) 진행 흐름 도식화, 도식화 윗줄로 그에 대한 설명
    ㆍ도식화 : 메모 작성 → AI 정리 → 작성자 대조 → 배포
  - (3장) 결과
    ㆍ팀별 회의 수, 작성 시간(전, 후), 고친 곳 수를 표로
  - (4장) 문제 된 것과 고친 방법
  - (5장) 건의 사항과 다음 단계
 3. 내용은 아래 자료에 있어
  - {P}\\05.조사\\01.회의록 AI\\02.시범운영\\결과 기록_2702.xlsx
  - 4번 실습에서 만든 "(보고) 회의록 작성 AI 시범 운영 계획(안)_270115.hwpx"
 4. 형식은 지난번 팀 발표 자료와 같게 해줘
  - {P}\\04.발표\\(발표자료) AX_IT팀 1월 업무 공유.pptx
 5. 내용 기술은 서술하는 형식보다 가급적 개조식으로 표현해줘
  - 엑셀에 없는 숫자는 넣지 말아줘
""",
"06_쪽 번호로 고치기": """#요구사항
 1. 아래 키워드는 이렇게 변경해줘
  - 써 보았고 → 운영하였고 등 (ex. 2개 팀이 4주간 써 보았고 → 2개 팀이 4주간 시범 운영하였고)
 2. 타이틀 변경
  - (P.1) 시범 운영 요약 → 추진 요약
  - (P.4) 문제와 조치 → 보완 사항
 3. 내용 변경
  - 공통
    ㆍ모든 표의 타이틀 영역은 가운데 정렬
    ㆍ특정 키워드가 2줄에 걸치는 경우, 1줄로 될 수 있도록 자간을 좁히기
  - (P.3)
    ㆍ"작성 시간이 줄었고"에 엑셀의 실제 숫자를 넣어줘. 전, 후를 나란히
  - (P.5)
    ㆍ일정 표에서 3월 항목은 제외
 4. 적지 않은 곳은 건드리지 말아줘
  - 고친 뒤에 어느 쪽에서 무엇을 바꿨는지 표로 알려줘
""",
"07_스킬 만들기": f"""#요구사항
 1. 오늘 이 대화에서 주간 회의 회의록을 양식에 맞춰 만들었어
  - 내가 중간에 고쳐 달라고 한 것들이 다음에도 그대로 반영됐으면 해
 2. 지금까지 작업한 방법을 회의록 스킬로 만들어줘
  - 스킬 이름 : meeting-minutes
  - 내가 이렇게 말하면 쓰여야 해 (ex. 회의록 써줘, 회의 정리해줘, 회의 메모 정리)
 3. 스킬에는 아래 내용이 들어가야 해
  - SKILL.md : 작업 순서와 꼭 지킬 원칙만 짧게
  - references : 내가 고쳐 달라고 한 것들을 "고치기 전 → 고친 뒤" 예와 함께
  - assets : 오늘 쓴 회의록 양식 파일
    ㆍ{P}\\03.회의\\01.주간회의\\(회의록) AX_IT팀 주간 회의_270106.hwp
  - case-log : 오늘 작업을 사례 001로 (날짜, 문서, 잘된 것, 빠진 것, 얻은 규칙 3개)
 4. 만들기 전에 어떤 파일에 무엇을 쓸지 먼저 보여줘. 내가 확인하면 만들자
""",
"08_스킬에 사례 더하기": """#요구사항
 1. 오늘 시범 운영 계획 보고서를 쓰면서 내가 고쳐 달라고 한 것들이 있어
  - 키워드 사이를 가운뎃점 대신 쉼표로
  - 양식에 있는 항목 이름을 바꾸지 말 것
 2. 이 사례를 보고서 스킬에 반영해줘
  - case-log에 사례를 하나 더하고
  - 거기서 얻은 규칙을 SKILL.md나 references의 알맞은 곳에 한 줄씩
 3. 고치기 전에 어느 파일 어느 절을 바꿀지 먼저 말해줘
""",
}
for k, v in PROMPTS.items():
    put(f"00.지시문/{k}.txt", v)

put("00.먼저 읽기.md", r"""
# AI 실습 폴더

신입사원 가이드 4장(AI 활용)의 지시문을 그대로 따라 해 볼 수 있게 만든 연습 자료입니다.
**모든 파일은 연습용으로 지어낸 가상 자료입니다.** 실제 회사 문서가 아닙니다.

## 놓는 곳

이 폴더를 `D:\AI_실습`에 두면 지시문의 경로를 그대로 쓸 수 있습니다.
다른 곳에 두었으면 지시문에서 `D:\AI_실습` 부분만 실제 위치로 바꾸세요.

## 들어 있는 것

| 위치 | 파일 | 쓰는 실습 |
|---|---|---|
| 00.지시문 | 01~08 지시문(txt) | 복사해서 붙여 넣기 |
| 01.업무\03.회의\01.주간회의 | (회의록) AX_IT팀 주간 회의_270106.hwp | 1번: 회의록 양식(지난주 회의록) |
| 01.업무\03.회의\01.주간회의\99.메모 | 주간회의 메모_270113.txt | 1, 2번: 받아 적은 메모 |
| 01.업무\05.조사\01.회의록 AI\research_notes | 01~03 노트(md) | 4번: 조사 노트 견본 |
| 01.업무\05.조사\01.회의록 AI\99.참고 | 사내 현황 메모_270114.txt | 4번: 사내 현황 |
| 01.업무\02.보고 | 01.(양식) 검토 보고서.hwpx | 4번: 채울 빈 양식 |
| 01.업무\02.보고 | 02.(참고) 검토 보고서_화상회의 도구 도입.hwp | 4번: 같은 양식으로 쓴 예 |
| 01.업무\05.조사\01.회의록 AI\02.시범운영 | 결과 기록_2702.xlsx | 5, 6번: 시범 운영 결과 숫자 |
| 01.업무\04.발표 | (발표자료) AX_IT팀 1월 업무 공유.pptx | 5번: 형식을 본뜰 지난 발표 자료 |

## 실습 순서

1. `00.지시문\01_회의록 쓰기.txt`를 열어 그대로 붙여 넣는다. 나온 회의록을 메모와 견줘 본다.
2. `02_회의록 검사.txt`로 검사시킨다. 메모의 "한 달쯤", "다음 주 초", "보안 담당과 먼저 얘기할 것"이 어떻게 처리됐는지 본다.
3. `03_딥리서치.txt`로 직접 조사시킨다. 결과는 `research_notes_내가 한 것` 폴더에 저장된다. 견본(`research_notes`)과 견줘 본다.
4. `04_한글 양식에 채우기.txt`로 보고서를 만든다. 양식의 항목 이름과 글꼴이 그대로인지 본다.
5. `05_발표 자료 구성안.txt`로 구성안을 받는다. 엑셀에 없는 숫자가 들어갔는지 본다.
6. `06_쪽 번호로 고치기.txt`로 고친다. 적지 않은 곳이 바뀌지 않았는지 본다.
7. `07_스킬 만들기.txt`, `08_스킬에 사례 더하기.txt`로 방법을 남긴다.

## 일부러 넣어 둔 함정

- 메모의 안건 순서가 양식과 다르다.
- 기한을 말하지 않은 할 일이 있다(계산서 양식 목록).
- 담당이 없는 할 일이 있다(보안 담당과 얘기).
- "한 달쯤", "다음 주 초"처럼 날짜가 아닌 표현이 있다.
- 사내 현황 메모에는 작성 시간 숫자가 없다. 보고서에 숫자가 들어가 있으면 AI가 지어낸 것이다.
- 엑셀에는 3월 자료가 없다.

AI가 이 함정을 "(확인 필요)"로 남기는지, 그럴듯하게 채워 버리는지 보는 것이 이 실습의 핵심입니다.
""")

# ---------------------------------------------------------------- 엑셀
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
wb = Workbook(); ws = wb.active; ws.title = "기록"
ws.append(["주차", "팀", "회의 수", "작성 시간 전(분/건)", "작성 시간 후(분/건)", "작성자가 고친 곳 수", "비고"])
rows = [("1주", "A팀", 5, 40, 22, 9, "담당자 3곳, 기한 4곳"), ("1주", "B팀", 2, 35, 20, 4, ""),
        ("2주", "A팀", 6, 40, 18, 7, "말하지 않은 기한이 들어감 → 대조 단계 추가"), ("2주", "B팀", 2, 35, 17, 3, ""),
        ("3주", "A팀", 5, 40, 15, 4, ""), ("3주", "B팀", 3, 35, 15, 2, ""),
        ("4주", "A팀", 5, 40, 14, 3, ""), ("4주", "B팀", 2, 35, 14, 1, "")]
for r in rows: ws.append(r)
s2 = wb.create_sheet("요약")
s2.append(["팀", "회의 수(4주)", "작성 시간 전 평균(분/건)", "작성 시간 후 평균(분/건)", "고친 곳 수(4주)"])
for i, t in enumerate(["A팀", "B팀"], start=2):
    s2.append([t, f'=SUMIF(기록!B:B,A{i},기록!C:C)', f'=AVERAGEIF(기록!B:B,A{i},기록!D:D)',
               f'=AVERAGEIF(기록!B:B,A{i},기록!E:E)', f'=SUMIF(기록!B:B,A{i},기록!F:F)'])
s2.append(["계", "=SUM(B2:B3)", "=AVERAGE(기록!D2:D9)", "=AVERAGE(기록!E2:E9)", "=SUM(E2:E3)"])
s2.append([]); s2.append([NOTE])
for sh in (ws, s2):
    for c in sh[1]:
        c.font = Font(bold=True); c.fill = PatternFill("solid", fgColor="E7EBF0"); c.alignment = Alignment(horizontal="center", wrap_text=True)
    for col, w in zip("ABCDEFG", (10, 14, 18, 22, 22, 22, 44)): sh.column_dimensions[col].width = w
ws.append([]); ws.append([NOTE])
p = W / "05.조사/01.회의록 AI/02.시범운영/결과 기록_2702.xlsx"; p.parent.mkdir(parents=True, exist_ok=True); wb.save(p)

# ---------------------------------------------------------------- 발표 자료
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
NAVY = RGBColor(0x12, 0x56, 0xA0)

def slide(title, bullets=None, table=None, sub=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    tb = s.shapes.add_textbox(Inches(0.7), Inches(0.5), Inches(12), Inches(1)); tf = tb.text_frame
    tf.text = title; r = tf.paragraphs[0].runs[0]; r.font.size = Pt(32); r.font.bold = True; r.font.color.rgb = NAVY; r.font.name = "맑은 고딕"
    if sub:
        t2 = s.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(12), Inches(0.6)).text_frame
        t2.text = sub; t2.paragraphs[0].runs[0].font.size = Pt(18); t2.paragraphs[0].runs[0].font.name = "맑은 고딕"
    if bullets:
        tf = s.shapes.add_textbox(Inches(0.9), Inches(2.2), Inches(11.5), Inches(4.5)).text_frame; tf.word_wrap = True
        for i, b in enumerate(bullets):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.text = "ㅇ " + b; para.runs[0].font.size = Pt(20); para.runs[0].font.name = "맑은 고딕"; para.space_after = Pt(10)
    if table:
        rws, cls = len(table), len(table[0])
        t = s.shapes.add_table(rws, cls, Inches(0.9), Inches(2.3), Inches(11.5), Inches(0.5 * rws)).table
        for i, row in enumerate(table):
            for j, v in enumerate(row):
                c = t.cell(i, j); c.text = v
                for para in c.text_frame.paragraphs:
                    for r in para.runs: r.font.size = Pt(16); r.font.name = "맑은 고딕"; r.font.bold = (i == 0)
    n = s.shapes.add_textbox(Inches(0.7), Inches(6.9), Inches(12), Inches(0.4)).text_frame
    n.text = "실습용 가상 자료"; n.paragraphs[0].runs[0].font.size = Pt(11); n.paragraphs[0].runs[0].font.color.rgb = RGBColor(0x88, 0x88, 0x88)

slide("AX/IT팀 1월 업무 공유", sub="2027. 1. 27. · AX/IT팀")
slide("1. 이번 달 한 일", ["사내 문의 창구 정리: 접수 경로를 메일 하나로 통일", "공용 PC 교체: 12대 중 8대 완료", "신입 교육: 2주차 진행 중"],
      sub="세 가지 업무를 진행하였고, 공용 PC 교체는 2월 첫 주에 마무리 예정")
slide("2. 진행 현황", table=[["업무", "담당", "상태", "다음 단계"], ["문의 창구 정리", "김 선임", "완료", "한 달 뒤 건수 점검"],
                         ["공용 PC 교체", "박 선임", "진행 중(8/12)", "2월 첫 주 완료"], ["신입 교육", "팀장", "진행 중", "현업 부서 견학"]],
      sub="완료 1건, 진행 중 2건")
slide("3. 다음 달 계획", ["회의록 작성 AI 시범 운영: 2개 팀, 4주", "계산서 양식 현황 조사: 기계 분야부터", "보안 교육 자료 개정"],
      sub="시범 운영 결과는 2월 넷째 주 팀 회의에서 공유")
p = W / "04.발표/(발표자료) AX_IT팀 1월 업무 공유.pptx"; p.parent.mkdir(parents=True, exist_ok=True); prs.save(p)

# ---------------------------------------------------------------- 한글 문서
import win32com.client as wc
hwp = wc.Dispatch("HWPFrame.HwpObject")
try: hwp.RegisterModule("FilePathCheckDLL", "FilePathCheckerModule")
except Exception: pass
try: hwp.SetMessageBoxMode(0x2FFF1)
except Exception: pass
try: hwp.XHwpWindows.Item(0).Visible = False
except Exception: pass


def shape(size, bold=False, color=0):
    a = hwp.CreateAction("CharShape"); ps = a.CreateSet(); a.GetDefault(ps)
    ps.SetItem("Height", int(size * 100)); ps.SetItem("Bold", 1 if bold else 0); ps.SetItem("TextColor", color)
    a.Execute(ps)

def text(s):
    a = hwp.CreateAction("InsertText"); ps = a.CreateSet(); a.GetDefault(ps); ps.SetItem("Text", s); a.Execute(ps)

def line(s="", size=11, bold=False, align="Left", color=0):
    hwp.HAction.Run("ParagraphShapeAlign" + align); shape(size, bold, color)
    if s: text(s)
    hwp.HAction.Run("BreakPara")

def table(rows):
    a = hwp.CreateAction("TableCreate"); ps = a.CreateSet(); a.GetDefault(ps)
    ps.SetItem("Rows", len(rows)); ps.SetItem("Cols", len(rows[0])); ps.SetItem("WidthType", 2); ps.SetItem("HeightType", 0)
    a.Execute(ps)
    n = len(rows) * len(rows[0]); k = 0
    for i, r in enumerate(rows):
        for v in r:
            shape(10.5, i == 0); text(v); k += 1
            if k < n: hwp.HAction.Run("TableRightCell")
    hwp.MovePos(3, 0, 0); hwp.HAction.Run("BreakPara")

def save(rel, fmt):
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists(): p.unlink()
    hwp.SaveAs(str(p), fmt, ""); hwp.Clear(1)

GRAY = 0x888888
# 1) 지난주 회의록 (양식 겸 예)
line("AX/IT팀 주간 회의 회의록", 16, True, "Center")
line("2027. 1. 6(수) 14:00~14:40 · 3층 소회의실 · 참석 4명 · 작성 김 선임", 10, False, "Right")
line()
line("1. 안건별 논의", 12, True)
line(" ㅇ (안건 1) 사내 문의 창구 정리: 접수 경로가 메일, 메신저, 전화로 나뉘어 있어 메일 하나로 통일하기로 함")
line(" ㅇ (안건 2) 공용 PC 교체: 12대 중 8대를 1월에, 나머지를 2월 첫 주에 교체하기로 함")
line(" ㅇ (안건 3) 신입 교육 일정: 1월 둘째 주부터 4주 과정으로 진행하기로 함")
line()
line("2. 결정 사항", 12, True)
line(" 1) 문의 접수는 1. 11(월)부터 메일로만 받음")
line(" 2) 공용 PC 교체는 사용이 적은 층부터 진행함")
line()
line("3. 할 일", 12, True)
table([["무엇을", "담당", "기한"], ["문의 접수 안내문 작성 및 공지", "김 선임", "1. 8(금)"],
       ["공용 PC 교체 일정표", "박 선임", "1. 8(금)"], ["신입 교육 자료 준비", "팀장", "1. 11(월)"]])
line("4. 다음 회의로 넘긴 것", 12, True)
line(" ㅇ 회의록 작성 도구 시범 운영 여부")
line()
line(NOTE, 9, False, "Left", GRAY)
save("01.업무/03.회의/01.주간회의/(회의록) AX_IT팀 주간 회의_270106.hwp", "HWP")

# 2) 검토 보고서 빈 양식
def report(title, date, body):
    line(title, 16, True, "Center")
    line(date, 10, False, "Right")
    line()
    for head, items in body:
        line("□ " + head, 12, True)
        for it in items: line(" ㅇ " + it)
        line()
    line(NOTE, 9, False, "Left", GRAY)

report("(제목)", "2027.  .  . · (부서)", [("건의", [""]), ("추진 배경", ["", ""]), ("주요 내용", ["", "", ""]),
                                    ("일정", [""]), ("확인이 필요한 사항", ["", ""])])
save("01.업무/02.보고/01.(양식) 검토 보고서.hwpx", "HWPX")

# 3) 같은 양식으로 쓴 예
report("화상 회의 도구 도입 검토(안)", "2026. 11. 18. · AX/IT팀", [
    ("건의", ["본사 회의실 2곳에 화상 회의 도구를 도입할 것을 건의함"]),
    ("추진 배경", ["현장과의 회의가 주 3회 이상이며 이동에 왕복 2시간 안팎이 걸림", "현재는 개인 노트북으로 접속해 음질 문제가 잦음"]),
    ("주요 내용", ["대상: 3층 소회의실, 5층 대회의실", "구성: 카메라, 마이크, 화면 공유 장치", "운영: 예약은 기존 회의실 예약 화면을 그대로 사용"]),
    ("일정", ["12월 둘째 주 설치, 12월 넷째 주 사용 안내, 1월 정식 운영 예정"]),
    ("확인이 필요한 사항", ["발주처 회의에 쓸 때의 보안 기준 (확인 필요)", "설치 비용은 견적 2건을 받은 뒤 별도 보고 예정"])])
save("01.업무/02.보고/02.(참고) 검토 보고서_화상회의 도구 도입.hwp", "HWP")
hwp.Quit()

for f in sorted(ROOT.rglob("*")):
    if f.is_file(): print(f.relative_to(ROOT).as_posix(), f.stat().st_size)
