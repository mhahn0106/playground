from pptx import Presentation
from pptx.util import Inches

prs = Presentation()

title_slide_layout = prs.slide_layouts[0]
bullet_slide_layout = prs.slide_layouts[1]
blank_slide_layout = prs.slide_layouts[6] # Often 6 or 5 is blank

# Slide 1: Title
slide = prs.slides.add_slide(title_slide_layout)
title = slide.shapes.title
subtitle = slide.placeholders[1]
title.text = "2026년 5월 황금연휴 도쿄 가족 여행"
subtitle.text = "고등학생 딸과 중학생 아들 모두가 만족하는 4박 5일 완벽 코스\n디즈니랜드 | 지브리 미술관 | 최고급 료칸"

def add_slide(prs, title_text, bullet_points):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    title_shape.text = title_text
    tf = body_shape.text_frame
    tf.text = bullet_points[0]
    for point in bullet_points[1:]:
        p = tf.add_paragraph()
        p.text = point
        p.level = 0
    return slide

# Slide 2: 개요
add_slide(prs, "여행 개요 및 컨셉", [
    "일정: 2026년 5월 1일 (금) ~ 5월 5일 (화) [4박 5일]",
    "여행지: 일본 도쿄 및 도쿄 근교(하코네)",
    "컨셉: 온 가족 취향 저격 맞춤형 투어",
    "  - 고등학생 딸: 시부야/하라주쿠 핫플 쇼핑 및 트렌디 인증샷",
    "  - 중학생 아들: 아키하바라 애니메이션 투어, 게임, 팀랩 플래닛",
    "  - 부모님: 전통 료칸(온천)과 미식(맛집 투어)",
    "  - 공통: 도쿄 디즈니랜드, 지브리 미술관"
])

# Slide 3: 추천 숙소 (호텔 및 료칸)
add_slide(prs, "추천 숙소 (가족 여행 최적화)", [
    "[도쿄 도심] 1~3일차 숙박: 신주쿠 그레이서리 호텔 (또는 게이오 플라자)",
    "  - 장점: 신주쿠는 하코네(로맨스카) 및 각 목적지(디즈니, 지브리) 이동의 최적 교통 요지!",
    "[료칸] 4일차 숙박: 하코네 코와키엔 텐유 (Hakone Kowakien Ten-yu)",
    "  - 장점: 전 객실 노천탕 딸린 최고급 료칸으로 부모님 만족도 100%",
    "  - 대안(도쿄 내): 온센 료칸 유엔 베테이 다이타 (도쿄 도심 속 료칸 숙박시)"
])

# Slide 4: 도쿄 관광지 위치 및 동선 맵
slide_map1 = add_slide(prs, "도쿄 핵심 관광지 위치 및 최적 동선", [
    "신주쿠(숙소)를 거점으로 서쪽(지브리)과 동쪽(디즈니, 아사쿠사)을 오가는 동선"
])
try:
    slide_map1.shapes.add_picture('map_tokyo.png', Inches(1), Inches(2), width=Inches(8))
except Exception as e:
    print(f"Could not add image map_tokyo.png: {e}")

# Slide 5: 1일차 일정 (최적 경로)
add_slide(prs, "1일차: 도쿄 입성 및 트렌디 스팟 투어 (딸 취향)", [
    "[경로] 하네다 공항 -> 신주쿠(호텔 짐보관) -> 하라주쿠 -> 시부야 -> 신주쿠",
    "오전: 하네다 공항 도착 및 신주쿠 호텔 체크인/점심 (오모테산도)",
    "오후: 하라주쿠 다케시타 거리 (크레페, 쇼핑)",
    "저녁: 시부야 스크램블 교차로 및 시부야 스카이 전망대 방문",
    "미식: 시부야 야키니쿠 맛집 (야키니쿠 토라지 등)"
])

# Slide 6: 2일차 일정 (최적 경로)
add_slide(prs, "2일차: 꿈과 환상의 세계, 도쿄 디즈니랜드", [
    "[경로] 신주쿠역 -> (JR 츄오선+게이요선) -> 마이하마역 (디즈니) -> 신주쿠역",
    "전일: 도쿄 디즈니랜드 방문",
    "  - 필수 코스: 미녀와 야수 '마법의 이야기' (DPA 강추)",
    "미식: 파크 내 테마 레스토랑 식사 및 알린 모찌",
    "저녁: 일렉트리컬 퍼레이드 및 불꽃놀이 명당 관람"
])

# Slide 7: 3일차 일정 (최적 경로)
add_slide(prs, "3일차: 지브리와 팝컬처 탐험 (아들 취향)", [
    "[경로] 신주쿠 -> 미타카(지브리) -> 아키하바라 -> 신주쿠",
    "오전: 미타카의 숲 지브리 미술관 관람 (사전 예약 100% 필수)",
    "점심: 키치죠지 맛집 - 사토우 멘치카츠 & 함박스테이크",
    "오후: 아키하바라 전자상가 (건담, 애니메이션 굿즈, 레트로 게임 투어)",
    "미식: 로컬 분위기 물씬 나는 아키하바라 돈카츠(마루고) 혹은 라멘"
])

# Slide 8: 4일차 일정 (최적 경로 & 료칸)
add_slide(prs, "4일차: 미디어아트 감상 후 하코네 료칸으로 이동", [
    "[경로] 신주쿠 -> 팀랩 플래닛(토요스) -> 신주쿠(로맨스카 탑승) -> 하코네 료칸",
    "오전: 오다이바/토요스 팀랩 플래닛(TeamLab Planets) 오감체험 전시",
    "점심: 츠키지 장외시장 혹은 신주쿠 복귀 후 식사",
    "오후: 신주쿠역에서 '로맨스카' 탑승 후 하코네-유모토로 이동 (약 1.5시간)",
    "저녁: 하코네 코와키엔 텐유 체크인 후 가이세키 요리(특식) 및 프라이빗 노천탕 휴식"
])

# Slide 9: 하코네 료칸 위치 및 이동 경로 맵
slide_map2 = add_slide(prs, "하코네 료칸 위치 및 이동 경로", [
    "도쿄 신주쿠에서 오다큐 로맨스카로 환승 없이 하코네로 직행"
])
try:
    slide_map2.shapes.add_picture('map_hakone.png', Inches(1), Inches(2), width=Inches(8))
except Exception as e:
    print(f"Could not add image map_hakone.png: {e}")

# Slide 10: 5일차 일정 (최적 경로)
add_slide(prs, "5일차: 하코네 관광 및 아쉬운 귀국", [
    "[경로] 하코네 료칸 -> 하코네 관광(오와쿠다니, 아시노코) -> 오다와라역 -> 하네다 공항",
    "오전: 료칸 조식 후 체크아웃, 오와쿠다니(쿠로타마고)와 하코네 해적선 관람",
    "점심: 하코네 유모토 온천가 소바 정식",
    "오후: 오다와라역에서 신칸센/환승을 통해 하네다 공항으로 직행",
    "저녁: 공항 내 면세점 마지막 쇼핑(로이스) 후 귀국"
])

prs.save("Family_Japan_Trip_2026.pptx")
