import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

# 1. 페이지 설정
st.set_page_config(
    page_title="통합 스마트 팩토리 시스템 (MES/QMS/ERP/WMS)",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. 가상 데이터 생성 (데모용)
@st.cache_data
def load_demo_data():
    # 생산/품질 데이터
    date_range = pd.date_range(end=datetime.today(), periods=7)
    prod_data = pd.DataFrame({
        "날짜": date_range.strftime("%m/%d"),
        "생산량(EA)": [1100, 1150, 1200, 1050, 1300, 1250, 1400],
        "불량수(EA)": [22, 18, 25, 15, 30, 22, 12]
    })
    prod_data["불량률(%)"] = round((prod_data["불량수(EA)"] / prod_data["생산량(EA)"]) * 100, 2)
    
    # WMS 재고 데이터
    inventory_data = pd.DataFrame({
        "품목코드": ["RM-001", "RM-002", "RM-003", "FP-001", "FP-002"],
        "품목명": ["철판 원자재", "알루미늄 바", "결합 나사", "완제품 A", "완제품 B"],
        "구분": ["원자재", "원자재", "부자재", "완제품", "완제품"],
        "현재재고": [500, 300, 5000, 120, 85],
        "안전재고": [200, 150, 2000, 100, 50],
        "창고위치": ["A-1", "A-2", "B-1", "C-1", "C-2"]
    })
    
    # ERP 인사/재무 요약
    erp_data = {
        "매출액": "₩ 45,200,000",
        "지출액": "₩ 28,400,000",
        "총원": "42명",
        "근태율": "98.2%"
    }
    
    return prod_data, inventory_data, erp_data

prod_df, inv_df, erp_info = load_demo_data()

# 3. 사이드바 메뉴 구성
st.sidebar.title("🏭 스마트 팩토리 ERP 시스템")
st.sidebar.markdown("---")
menu = st.sidebar.radio(
    "시스템 선택",
    ["📊종합 대시보드", "⚙️ MES (생산관리)", "🔍 QMS (품질관리)", "💼 ERP (전사자원관리)", "📦 WMS (창고관리)"]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **시스템 안내**\n본 화면은 MES, QMS, ERP, WMS 기능이 통합된 Mini 관제탑입니다.")

# ==============================================================================
# [메뉴 1] 종합 대시보드
# ==============================================================================
if menu == "📊종합 대시보드":
    st.title("📊 통합 실시간 모니터링 대시보드")
    st.caption("공장 내 모든 시스템(MES/QMS/ERP/WMS)의 핵심 지표를 한눈에 확인합니다.")
    
    # 상단 KPI 메트릭 (주요 지표 추출)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric(label="오늘 총 생산량 (MES)", value=f"{prod_df['생산량(EA)'].iloc[-1]:,} EA", delta="익일 대비 +12%")
    with col2:
        st.metric(label="평균 불량률 (QMS)", value=f"{prod_df['불량률(%)'].iloc[-1]} %", delta="-0.4%", delta_color="inverse")
    with col3:
        st.metric(label="금일 누적 매출 (ERP)", value=erp_info["매출액"])
    with col4:
        low_stock = inv_df[inv_df["현재재고"] <= inv_df["안전재고"]].shape[0]
        st.metric(label="재고 부족 품목 (WMS)", value=f"{low_stock} 건", delta="주의" if low_stock > 0 else "정상", delta_color="inverse")

    st.markdown("---")
    
    # 차트 레이아웃
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("📈 최근 7일 생산 추이 (MES)")
        fig_prod = px.line(prod_df, x="날짜", y="생산량(EA)", text="생산량(EA)", markers=True)
        st.plotly_chart(fig_prod, use_container_width=True)
        
    with c2:
        st.subheader("🛒 창고별 재고 현황 (WMS)")
        fig_inv = px.bar(inv_df, x="품목명", y="현재재고", color="구분", barmode="group")
        st.plotly_chart(fig_inv, use_container_width=True)

# ==============================================================================
# [메뉴 2] MES (생산관리시스템)
# ==============================================================================
elif menu == "⚙️ MES (생산관리)":
    st.title("⚙️ Manufacturing Execution System (MES)")
    st.subheader("실시간 작업 지시 및 작업 공정 현황")
    
    tab1, tab2 = st.tabs(["생산 지시/실적", "설비 가동 현황"])
    
    with tab1:
        st.markdown("### 📝 금일 생산 계획 및 실적")
        # 가상의 라인별 공정 데이터
        line_data = pd.DataFrame({
            "라인명": ["A라인 (프레스)", "B라인 (용접)", "C라인 (조립)"],
            "목표량": [500, 500, 400],
            "생산량": [480, 450, 320],
            "진척률": ["96%", "90%", "80%"],
            "상태": ["가동중", "가동중", "정비중"]
        })
        st.table(line_data)
        
        # 생산 투입 등록 Form
        with st.expander("➕ 실적 수동 등록"):
            with st.form("mes_form"):
                line_sel = st.selectbox("작업 라인", ["A라인", "B라인", "C라인"])
                count = st.number_input("생산 수량 등록", min_value=0, value=100)
                submit = st.form_submit_button("등록하기")
                if submit:
                    st.success(f"[{line_sel}] {count} EA 실적 등록 완료!")

    with tab2:
        st.markdown("### 🖥️ 설비 가동률 및 에러 로그")
        col_m1, col_m2 = st.columns(2)
        col_m1.metric("설비 종합 효율 (OEE)", "92.4 %")
        col_m2.metric("가동 시간 / 부하 시간", "22.5hr / 24hr")
        
        st.code("""
        [08:00] A라인 프레스 설비 가동 시작
        [11:24] C라인 조립 로봇 센서 일시 오류 (5분간 정지 후 조치""")