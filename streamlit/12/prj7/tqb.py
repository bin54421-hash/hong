import streamlit as st

menu = st.sidebar.selectbox("메뉴", ["생산", "품질", "설비"])
name = st.sidebar.text_input("사용자")

st.write(menu)

tab1, tab2, tab3 = st.tabs(["생산", "품질" "검수"])
with tab1:
    st.write("생산 정보")
    # 상세보기 expander
    st.write("생산량")
    st.write("불량률")
    st.write("설비상태")
with tab2:
    st.write("품질 정보")
    # 제품 상세 expander
    st.write("제품명")
    st.write("LOT")
    st.write("생산일")
with tab3:
    st.write("설비 정보")


