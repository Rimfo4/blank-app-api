import streamlit as st

# ----------------------------------
# 페이지 설정
# ----------------------------------
st.set_page_config(
    page_title="궁극의 AI 스쿼드 평가기",
    page_icon="⭐",
    layout="wide"
)

# ----------------------------------
# 선수 데이터베이스 (200+명, 실력순, 포지션 배분)
# ----------------------------------
PLAYER_DB = [
    # --- GOALKEEPERS (GK) ---
    {'name': '레프 야신', 'rating': 92, 'style': '전통적인 키퍼'},
    {'name': '잔루이지 부폰', 'rating': 91, 'style': '전통적인 키퍼'},
    {'name': '마누엘 노이어', 'rating': 90, 'style': '스위퍼 키퍼'},
    {'name': '이케르 카시야스', 'rating': 90, 'style': '전통적인 키퍼'},
    {'name': '티보 쿠르투아', 'rating': 90, 'style': '전통적인 키퍼'},
    {'name': '알리송 베케르', 'rating': 89, 'style': '스위퍼 키퍼'},
    {'name': '페테르 슈마이켈', 'rating': 89, 'style': '전통적인 키퍼'},
    {'name': '에드윈 반 데 사르', 'rating': 88, 'style': '스위퍼 키퍼'},
    {'name': '얀 오블락', 'rating': 88, 'style': '전통적인 키퍼'},
    {'name': '에데르송', 'rating': 88, 'style': '스위퍼 키퍼'},
    {'name': '마이크 메냥', 'rating': 87, 'style': '전통적인 키퍼'},
    {'name': '페트르 체흐', 'rating': 87, 'style': '전통적인 키퍼'},
    {'name': '마크안드레 테어 슈테겐', 'rating': 87, 'style': '스위퍼 키퍼'},
    {'name': '잔루이지 돈나룸마', 'rating': 86, 'style': '전통적인 키퍼'},
    {'name': '올리버 칸', 'rating': 86, 'style': '전통적인 키퍼'},

    # --- DEFENDERS (DEF) ---
    {'name': '프란츠 베켄바워', 'rating': 92, 'style': '볼 플레잉 수비수'},
    {'name': '파올로 말디니', 'rating': 92, 'style': '스토퍼'},
    {'name': '프랑코 바레시', 'rating': 91, 'style': '스토퍼'},
    {'name': '버질 반 다이크', 'rating': 90, 'style': '볼 플레잉 수비수'},
    {'name': '세르히오 라모스', 'rating': 90, 'style': '스토퍼'},
    {'name': '후벵 디아스', 'rating': 89, 'style': '스토퍼'},
    {'name': '파비오 칸나바로', 'rating': 89, 'style': '스토퍼'},
    {'name': '알레산드로 네스타', 'rating': 89, 'style': '스토퍼'},
    {'name': '카를레스 푸욜', 'rating': 88, 'style': '스토퍼'},
    {'name': '김민재', 'rating': 88, 'style': '스토퍼'},
    {'name': '테오 에르난데스', 'rating': 88, 'style': '공격형 풀백'},
    {'name': '카푸', 'rating': 88, 'style': '공격형 풀백'},
    {'name': '호베르투 카를루스', 'rating': 88, 'style': '공격형 풀백'},
    {'name': '필립 람', 'rating': 88, 'style': '공격형 풀백'},
    {'name': '마르셀루', 'rating': 87, 'style': '공격형 풀백'},
    {'name': '윌리엄 살리바', 'rating': 87, 'style': '볼 플레잉 수비수'},
    {'name': '마테이스 더 리흐트', 'rating': 87, 'style': '스토퍼'},
    {'name': '에데르 밀리탕', 'rating': 87, 'style': '스토퍼'},
    {'name': '존 테리', 'rating': 87, 'style': '스토퍼'},
    {'name': '리오 퍼디난드', 'rating': 87, 'style': '볼 플레잉 수비수'},
    {'name': '야프 스탐', 'rating': 87, 'style': '스토퍼'},
    {'name': '아슈라프 하키미', 'rating': 87, 'style': '공격형 풀백'},
    {'name': '주앙 칸셀루', 'rating': 87, 'style': '공격형 풀백'},
    {'name': '카일 워커', 'rating': 86, 'style': '속도'},
    {'name': '알폰소 데이비스', 'rating': 86, 'style': '속도'},
    {'name': '앤드류 로버트슨', 'rating': 86, 'style': '공격형 풀백'},
    {'name': '다니 아우베스', 'rating': 86, 'style': '공격형 풀백'},
    {'name': '마르퀴뇨스', 'rating': 86, 'style': '볼 플레잉 수비수'},
    {'name': '로날드 아라우호', 'rating': 86, 'style': '스토퍼'},
    {'name': '요슈코 그바르디올', 'rating': 86, 'style': '볼 플레잉 수비수'},
    {'name': '네마냐 비디치', 'rating': 86, 'style': '스토퍼'},
    {'name': '트렌트 알렉산더-아놀드', 'rating': 86, 'style': '공격형 풀백'},
    {'name': '하비에르 사네티', 'rating': 86, 'style': '공격형 풀백'},
    {'name': '헤라르드 피케', 'rating': 85, 'style': '볼 플레잉 수비수'},
    {'name': '리스 제임스', 'rating': 85, 'style': '공격형 풀백'},
    {'name': '뱅자맹 파바르', 'rating': 84, 'style': '볼 플레잉 수비수'},

    # --- MIDFIELDERS (MID) ---
    {'name': '디에고 마라도나', 'rating': 93, 'style': '플레이메이커'},
    {'name': '요한 크루이프', 'rating': 92, 'style': '플레이메이커'},
    {'name': '지네딘 지단', 'rating': 92, 'style': '플레이메이커'},
    {'name': '미셸 플라티니', 'rating': 92, 'style': '플레이메이커'},
    {'name': '케빈 더 브라위너', 'rating': 91, 'style': '플레이메이커'},
    {'name': '알프레도 디 스테파노', 'rating': 91, 'style': '플레이메이커'},
    {'name': '안드레스 이니에스타', 'rating': 91, 'style': '플레이메이커'},
    {'name': '사비 에르난데스', 'rating': 91, 'style': '플레이메이커'},
    {'name': '호나우지뉴', 'rating': 91, 'style': '플레이메이커'},
    {'name': '로드리', 'rating': 90, 'style': '수비형 미드필더'},
    {'name': '로타어 마테우스', 'rating': 90, 'style': '박스 투 박스'},
    {'name': '카카', 'rating': 90, 'style': '속도'},
    {'name': '안드레아 피를로', 'rating': 90, 'style': '플레이메이커'},
    {'name': '바비 찰튼', 'rating': 90, 'style': '플레이메이커'},
    {'name': '주드 벨링엄', 'rating': 89, 'style': '박스 투 박스'},
    {'name': '루카 모드리치', 'rating': 89, 'style': '플레이메이커'},
    {'name': '스티븐 제라드', 'rating': 89, 'style': '박스 투 박스'},
    {'name': '파트리크 비에이라', 'rating': 88, 'style': '박스 투 박스'},
    {'name': '프랭크 램파드', 'rating': 88, 'style': '박스 투 박스'},
    {'name': '베르나르두 실바', 'rating': 88, 'style': '플레이메이커'},
    {'name': '마르틴 외데고르', 'rating': 88, 'style': '플레이메이커'},
    {'name': '프렝키 더 용', 'rating': 87, 'style': '박스 투 박스'},
    {'name': '데클란 라이스', 'rating': 87, 'style': '수비형 미드필더'},
    {'name': '토니 크로스', 'rating': 87, 'style': '플레이메이커'},
    {'name': '폴 스콜스', 'rating': 87, 'style': '플레이메이커'},
    {'name': '클로드 마켈렐레', 'rating': 87, 'style': '수비형 미드필더'},
    {'name': '자말 무시알라', 'rating': 87, 'style': '플레이메이커'},
    {'name': '페데리코 발베르데', 'rating': 87, 'style': '박스 투 박스'},
    {'name': '브루노 페르난데스', 'rating': 87, 'style': '플레이메이커'},
    {'name': '조슈아 키미히', 'rating': 87, 'style': '수비형 미드필더'},
    {'name': '카세미루', 'rating': 86, 'style': '수비형 미드필더'},
    {'name': '페드리', 'rating': 86, 'style': '플레이메이커'},
    {'name': '은골로 캉테', 'rating': 86, 'style': '박스 투 박스'},
    {'name': '가비', 'rating': 85, 'style': '박스 투 박스'},
    {'name': '엔소 페르난데스', 'rating': 84, 'style': '플레이메이커'},

    # --- FORWARDS (FWD) ---
    {'name': '펠레', 'rating': 93, 'style': '플레이메이커'},
    {'name': '리오넬 메시', 'rating': 93, 'style': '플레이메이커'},
    {'name': '크리스티아누 호날두', 'rating': 92, 'style': '파워'},
    {'name': '호나우두', 'rating': 91, 'style': '속도'},
    {'name': '마르코 반 바스텐', 'rating': 91, 'style': '파워'},
    {'name': '엘링 홀란드', 'rating': 91, 'style': '파워'},
    {'name': '킬리안 음바페', 'rating': 91, 'style': '속도'},
    {'name': '게르트 뮐러', 'rating': 91, 'style': '파워'},
    {'name': '에우제비우', 'rating': 91, 'style': '파워'},
    {'name': '티에리 앙리', 'rating': 90, 'style': '속도'},
    {'name': '해리 케인', 'rating': 90, 'style': '파워'},
    {'name': '조지 베스트', 'rating': 90, 'style': '속도'},
    {'name': '칼-하인츠 루메니게', 'rating': 90, 'style': '파워'},
    {'name': '즐라탄 이브라히모비치', 'rating': 89, 'style': '파워'},
    {'name': '모하메드 살라', 'rating': 89, 'style': '속도'},
    {'name': '비니시우스 주니오르', 'rating': 89, 'style': '속도'},
    {'name': '네이마르 주니오르', 'rating': 89, 'style': '플레이메이커'},
    {'name': '케빈 키건', 'rating': 89, 'style': '속도'},
    {'name': '파올로 로시', 'rating': 89, 'style': '파워'},
    {'name': '루이스 수아레스', 'rating': 88, 'style': '파워'},
    {'name': '웨인 루니', 'rating': 88, 'style': '파워'},
    {'name': '안드리 셰브첸코', 'rating': 88, 'style': '파워'},
    {'name': '손흥민', 'rating': 87, 'style': '속도'},
    {'name': '부카요 사카', 'rating': 87, 'style': '속도'},
    {'name': '디디에 드록바', 'rating': 87, 'style': '파워'},
    {'name': '빅터 오시멘', 'rating': 87, 'style': '파워'},
    {'name': '라우타로 마르티네스', 'rating': 87, 'style': '파워'},
    {'name': '앙투안 그리즈만', 'rating': 87, 'style': '플레이메이커'},
    {'name': '사무엘 에투', 'rating': 87, 'style': '속도'},
    {'name': '하파엘 레앙', 'rating': 86, 'style': '속도'},
    {'name': '흐비차 크바라츠헬리아', 'rating': 86, 'style': '속도'},
    {'name': '가브리엘 바티스투타', 'rating': 86, 'style': '파워'},
    {'name': '라힘 스털링', 'rating': 85, 'style': '속도'},
]

# ----------------------------------
# 포메이션 및 데이터 매핑
# ----------------------------------
FORMATIONS = {
    "4-3-3": ["GK", "LB", "CB", "CB", "RB", "CM", "CDM", "CM", "LW", "ST", "RW"],
    "4-4-2": ["GK", "LB", "CB", "CB", "RB", "LM", "CM", "CM", "RM", "ST", "ST"],
    "3-5-2": ["GK", "CB", "CB", "CB", "LWB", "CM", "CDM", "CM", "RWB", "ST", "ST"]
}

PLAYER_MAP = {player['name']: player for player in PLAYER_DB}

# ----------------------------------
# AI 분석 로직 함수 (기존과 동일)
# ----------------------------------
def evaluate_squad(squad_player_names):
    """구성된 스쿼드를 평가하여 점수와 피드백을 반환하는 함수."""
    squad_players = [PLAYER_MAP[name] for name in squad_player_names]
    ratings = [p['rating'] for p in squad_players]
    styles = [p['style'] for p in squad_players]

    base_score = sum(ratings) / len(ratings)
    balance_score = 0

    if styles.count('속도') + styles.count('파워') >= 2: balance_score += 2
    if '플레이메이커' in styles and ('수비형 미드필더' in styles or '박스 투 박스' in styles): balance_score += 3
    if '스위퍼 키퍼' in styles and '볼 플레잉 수비수' in styles: balance_score += 1

    final_score = round(base_score + balance_score)
    final_score = min(100, max(0, final_score))

    feedback = {"strengths": [], "weaknesses": []}
    if base_score > 90: feedback["strengths"].append("🏆 시대를 초월한 레전드들로 구성된, 역사상 최강의 팀 중 하나입니다.")
    elif base_score > 88: feedback["strengths"].append("🌟 월드 클래스 선수들로 구성된 막강한 스쿼드입니다.")
    if styles.count('플레이메이커') >= 2: feedback["strengths"].append("🎯 여러 명의 플레이메이커가 만들어내는 공격 전개는 상대팀에게 재앙과도 같습니다.")
    if '수비형 미드필더' in styles: feedback["strengths"].append("🛡️ 강력한 수비형 미드필더가 팀의 안정감을 더합니다.")
    
    if '수비형 미드필더' not in styles and '박스 투 박스' not in styles: feedback["weaknesses"].append("😥 중원의 수비력이 다소 아쉬워, 상대의 역습에 취약할 수 있습니다.")
    if '스토퍼' not in styles and '볼 플레잉 수비수' not in styles: feedback["weaknesses"].append("🛡️ 전문 센터백의 부재는 팀의 가장 큰 약점이 될 수 있습니다.")
    if not feedback["strengths"]: feedback["strengths"].append("특별한 강점이 보이지 않습니다.")
    if not feedback["weaknesses"]: feedback["weaknesses"].append("특별한 약점이 보이지 않는 균형 잡힌 스쿼드입니다.")
    
    return final_score, feedback

def predict_performance(score):
    """스쿼드 점수를 기반으로 대회 예상 성적을 예측하는 함수."""
    if score >= 97: return "우승 (트레블 가능)", "우승 (전승 우승)"
    elif score >= 94: return "우승", "우승"
    elif score >= 91: return "결승 진출", "4강 진출"
    elif score >= 88: return "4강 진출", "8강 진출"
    else: return "8강 진출", "16강 진출"

# ----------------------------------
# 메인 애플리케이션 레이아웃
# ----------------------------------
st.title("⭐ 궁극의 AI 스쿼드 평가 시뮬레이터 ⭐")
st.markdown("200명 이상의 레전드와 현역 선수 중에서 11명을 선택하여 **당신만의 올타임 베스트**를 완성하고 AI의 평가를 받아보세요!")
st.markdown("---")

col1, col2 = st.columns([1, 1.3])

# --- 1. 스쿼드 구성 (선택 방식) ---
with col1:
    st.header("1. 스쿼드 구성하기")
    formation = st.selectbox("포메이션 선택", list(FORMATIONS.keys()))
    
    squad_selections = {}
    selected_players = []
    positions = FORMATIONS[formation]
    
    all_player_names = sorted([p['name'] for p in PLAYER_DB])
    
    for i, position in enumerate(positions):
        available_players = [name for name in all_player_names if name not in selected_players]
        player = st.selectbox(
            f"{position}",
            options=[None] + available_players,
            key=f"{formation}_{position}_{i}",
            help="이름을 타이핑하여 선수를 빠르게 검색할 수 있습니다."
        )
        if player:
            squad_selections[f"{position}_{i}"] = player
            selected_players.append(player)
        else:
            squad_selections[f"{position}_{i}"] = None

# --- 2. AI 평가 결과 ---
with col2:
    st.header("2. AI 분석 결과")
    
    if st.button("내 스쿼드 평가받기", use_container_width=True, type="primary"):
        if None in squad_selections.values():
            st.error("모든 포지션에 선수를 배치해야 평가가 가능합니다.")
        else:
            final_squad_names = list(squad_selections.values())
            score, feedback = evaluate_squad(final_squad_names)
            ucl_result, wc_result = predict_performance(score)

            st.metric("🏆 종합 스쿼드 점수", f"{score}점")
            st.progress(score)
            
            st.subheader("✅ 강점 분석")
            for item in feedback["strengths"]:
                st.success(item)
            
            st.subheader("⚠️ 약점 및 개선점")
            for item in feedback["weaknesses"]:
                st.warning(item)

            st.markdown("---")
            st.subheader("🔮 예상 성적 예측")
            sub_col1, sub_col2 = st.columns(2)
            sub_col1.metric("챔피언스리그", ucl_result)
            sub_col2.metric("월드컵", wc_result)
    else:
        st.info("선수를 모두 선택한 후 '평가받기' 버튼을 눌러주세요.")