import streamlit as st

# 세션 상태(Session State)를 활용해 안내 메시지 제어
if "started" not in st.session_state:
    st.session_state.started = False

# 앱 제목 및 소개
st.title("♻️ 플라스틱 분리배출 판별기")
st.caption("플라스틱 재질을 선택하면 올바른 분리배출 방법을 안내해 드립니다.")

# 1. 분류 가능 플라스틱 목록 표시
st.subheader("📋 분류 가능 플라스틱 종류")
plastic_list = ["1.PET", "2.PP", "3.OTHER"]

# 깔끔하게 리스트 형태로 보여주기 위해 st.markdown 사용
for material in plastic_list:
    st.markdown(f"- **{material}**")

st.divider()  # 구분선

# 2. 분류 시작 버튼
if not st.session_state.started:
    if st.button("플라스틱 분류 시작하기", type="primary"):
        st.session_state.started = True
        st.rerun()

# 3. 분류 로직 실행
if st.session_state.started:
    st.success("✅ 플라스틱 분류를 시작합니다!")
    
    # 셀렉트 박스를 이용해 안전하게 입력 받기
    choice_label = st.selectbox(
        "플라스틱 재질을 선택하세요:",
        options=["선택하세요", "1. PET", "2. PP", "3. OTHER"]
    )
    
    # 선택에 따른 결과 출력
    if choice_label == "1. PET":
        st.info("🥤 **1. PET**")
        st.write("라벨을 분리한 뒤에 이물질을 씻어 페트병 전용 분리배출함에 넣으세요.")
        
    elif choice_label == "2. PP":
        st.info("🍱 **2. PP**")
        st.write("이물질을 씻은 뒤 플라스틱 전용 분리배출함에 넣으세요.")
        
    elif choice_label == "3. OTHER":
        st.warning("⚠️ **3. OTHER**")
        st.write("여러 물질들이 혼합되어 있어 재활용하기 어려운 플라스틱입니다. **종량제 봉투**에 넣어 버려주세요.")
        
    elif choice_label == "선택하세요":
        st.light("위의 드롭다운 메뉴에서 플라스틱 재질을 선택해 주세요.")
        
    # 다시 시작하고 싶을 때를 위한 리셋 버튼
    if st.button("처음으로 돌아가기"):
        st.session_state.started = False
        st.rerun()