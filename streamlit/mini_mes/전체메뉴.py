import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from pathlib import Path
from datetime import datetime

# ============================================================
# 1. 페이지 설정
# ============================================================

st.set_page_config(
    page_title="Interior MES",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. DB 경로
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "sql" / "interior_mes.db"


# ============================================================
# 3. DB 연결
# ============================================================


def get_connection():

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH, check_same_thread=False)

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


# ============================================================
# 4. 테이블 생성
# ============================================================


def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    # --------------------------------------------------------
    # 프로젝트
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS project (
            project_id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_name TEXT NOT NULL,
            client_name TEXT,
            address TEXT,
            start_date TEXT,
            end_date TEXT,
            status TEXT DEFAULT '진행중'
        )
    """)

    # --------------------------------------------------------
    # 작업 공정
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS process (
            process_id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            process_name TEXT NOT NULL,
            process_order INTEGER,
            planned_start TEXT,
            planned_end TEXT,
            progress INTEGER DEFAULT 0,
            status TEXT DEFAULT '대기',
            manager TEXT,
            FOREIGN KEY(project_id)
            REFERENCES project(project_id)
        )
    """)

    # --------------------------------------------------------
    # 문제 상황
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issue (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            process_id INTEGER,
            issue_type TEXT,
            description TEXT,
            severity TEXT,
            status TEXT DEFAULT '미해결',
            reported_date TEXT,
            FOREIGN KEY(project_id)
            REFERENCES project(project_id),

            FOREIGN KEY(process_id)
            REFERENCES process(process_id)
        )
    """)

    # --------------------------------------------------------
    # 자재
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS material (
            material_id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            material_name TEXT,
            planned_quantity REAL,
            received_quantity REAL,
            used_quantity REAL,
            unit TEXT,
            status TEXT DEFAULT '정상',

            FOREIGN KEY(project_id)
            REFERENCES project(project_id)
        )
    """)

    # --------------------------------------------------------
    # 주문
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customer_order (
            order_id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_no TEXT UNIQUE NOT NULL,

            project_id INTEGER NOT NULL,

            customer_name TEXT,

            order_date TEXT,

            order_status TEXT DEFAULT '접수',

            FOREIGN KEY(project_id)
            REFERENCES project(project_id)
        )
    """)

    # --------------------------------------------------------
    # 주문별 자재
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_material (
            order_material_id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_id INTEGER NOT NULL,

            material_id INTEGER NOT NULL,

            quantity REAL DEFAULT 0,

            FOREIGN KEY(order_id)
            REFERENCES customer_order(order_id),

            FOREIGN KEY(material_id)
            REFERENCES material(material_id)
        )
    """)

    # --------------------------------------------------------
    # 공정별 자재 사용
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS process_material (
            process_material_id INTEGER PRIMARY KEY AUTOINCREMENT,

            process_id INTEGER NOT NULL,

            material_id INTEGER NOT NULL,

            used_quantity REAL DEFAULT 0,

            FOREIGN KEY(process_id)
            REFERENCES process(process_id),

            FOREIGN KEY(material_id)
            REFERENCES material(material_id)
        )
    """)

    # --------------------------------------------------------
    # 정방향 추적 불량
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS defect_trace (
            defect_id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_id INTEGER NOT NULL,

            process_id INTEGER NOT NULL,

            material_id INTEGER,

            defect_type TEXT,

            defect_description TEXT,

            defect_date TEXT,

            severity TEXT,

            action TEXT,

            status TEXT DEFAULT '미조치',

            FOREIGN KEY(order_id)
            REFERENCES customer_order(order_id),

            FOREIGN KEY(process_id)
            REFERENCES process(process_id),

            FOREIGN KEY(material_id)
            REFERENCES material(material_id)
        )
    """)

    conn.commit()
    conn.close()


# ============================================================
# 5. 샘플 데이터
# ============================================================


def create_sample_data():

    conn = get_connection()
    cursor = conn.cursor()

    # --------------------------------------------------------
    # 프로젝트
    # --------------------------------------------------------

    cursor.execute("SELECT COUNT(*) FROM project")

    if cursor.fetchone()[0] == 0:

        cursor.execute(
            """
            INSERT INTO project (
                project_name,
                client_name,
                address,
                start_date,
                end_date,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """,
            (
                "부산 아파트 인테리어",
                "홍길동",
                "부산광역시",
                "2026-07-01",
                "2026-08-30",
                "진행중",
            ),
        )

    # --------------------------------------------------------
    # 프로젝트 ID
    # --------------------------------------------------------

    cursor.execute("SELECT project_id FROM project LIMIT 1")

    project_id = cursor.fetchone()[0]

    # --------------------------------------------------------
    # 공정
    # --------------------------------------------------------

    cursor.execute("SELECT COUNT(*) FROM process")

    if cursor.fetchone()[0] == 0:

        processes = [
            ("현장 실측", 1, 100, "완료", "김철수"),
            ("철거", 2, 100, "완료", "이영희"),
            ("목공", 3, 80, "진행중", "박민수"),
            ("전기", 4, 60, "지연", "김철수"),
            ("설비", 5, 50, "진행중", "이영희"),
            ("타일", 6, 30, "진행중", "박민수"),
            ("도장", 7, 20, "대기", "김철수"),
            ("바닥", 8, 10, "대기", "이영희"),
            ("가구", 9, 0, "대기", "박민수"),
            ("조명", 10, 0, "대기", "김철수"),
            ("청소", 11, 0, "대기", "이영희"),
            ("최종검수", 12, 0, "대기", "김철수"),
        ]

        for process in processes:

            cursor.execute(
                """
                INSERT INTO process (
                    project_id,
                    process_name,
                    process_order,
                    progress,
                    status,
                    manager
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    project_id,
                    process[0],
                    process[1],
                    process[2],
                    process[3],
                    process[4],
                ),
            )

    # --------------------------------------------------------
    # 자재 샘플
    # --------------------------------------------------------

    cursor.execute("SELECT COUNT(*) FROM material")

    if cursor.fetchone()[0] == 0:

        materials = [
            ("타일 A", 100, 100, 50, "㎡"),
            ("시멘트", 50, 50, 30, "포대"),
            ("도료", 20, 20, 5, "통"),
            ("전선", 500, 500, 200, "m"),
        ]

        for material in materials:

            cursor.execute(
                """
                INSERT INTO material (
                    project_id,
                    material_name,
                    planned_quantity,
                    received_quantity,
                    used_quantity,
                    unit
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """,
                (
                    project_id,
                    material[0],
                    material[1],
                    material[2],
                    material[3],
                    material[4],
                ),
            )

    conn.commit()
    conn.close()


# ============================================================
# 6. 데이터 조회
# ============================================================


def get_processes():

    conn = get_connection()

    df = pd.read_sql_query(
        """

        SELECT

            process_id,

            process_name,

            process_order,

            progress,

            status,

            manager

        FROM process

        ORDER BY process_order

    """,
        conn,
    )

    conn.close()

    return df


def get_issues():

    conn = get_connection()

    df = pd.read_sql_query(
        """

        SELECT

            issue.issue_id,

            process.process_name,

            issue.issue_type,

            issue.description,

            issue.severity,

            issue.status,

            issue.reported_date

        FROM issue

        LEFT JOIN process

        ON issue.process_id =
           process.process_id

        ORDER BY issue.issue_id DESC

    """,
        conn,
    )

    conn.close()

    return df


# ============================================================
# 7. DB 초기화
# ============================================================

create_tables()

create_sample_data()


# ============================================================
# 8. 사이드바
# ============================================================

st.sidebar.title("🏠 INTERIOR MES")

st.sidebar.markdown("인테리어 현장 관리 시스템")


menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "📊 대시보드",
        "🏗️ 작업공정",
        "📈 공정률",
        "🚧 현재진행상황",
        "⚠️ 문제상황",
        "📦 주문관리",
        "🔎 정방향 추적",
    ],
)


# ============================================================
# 9. 데이터
# ============================================================

process_df = get_processes()

issue_df = get_issues()


# ============================================================
# 10. 대시보드
# ============================================================

if menu == "📊 대시보드":

    st.title("🏠 INTERIOR MES")

    st.subheader("인테리어 현장 통합 관리 대시보드")

    if not process_df.empty:

        total_progress = process_df["progress"].mean()

    else:

        total_progress = 0

    total_process = len(process_df)

    working_process = len(process_df[process_df["status"] == "진행중"])

    delay_process = len(process_df[process_df["status"] == "지연"])

    open_issue = len(issue_df[issue_df["status"] != "해결"])

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric("전체 공정률", f"{total_progress:.1f}%")

    with col2:

        st.metric("전체 공정", f"{total_process}개")

    with col3:

        st.metric("지연 공정", f"{delay_process}개")

    with col4:

        st.metric("미해결 문제", f"{open_issue}건")

    st.divider()

    st.subheader("📈 공정별 진행률")

    if not process_df.empty:

        fig = px.bar(
            process_df,
            x="process_name",
            y="progress",
            text="progress",
            range_y=[0, 100],
            title="인테리어 공정 진행률",
        )

        fig.update_traces(texttemplate="%{text}%", textposition="outside")

        st.plotly_chart(fig, use_container_width=True)


# ============================================================
# 11. 작업공정
# ============================================================

elif menu == "🏗️ 작업공정":

    st.title("🏗️ 작업공정 관리")

    st.dataframe(
        process_df[["process_order", "process_name", "progress", "status", "manager"]],
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# 12. 공정률
# ============================================================

elif menu == "📈 공정률":

    st.title("📈 공정률 관리")

    for index, row in process_df.iterrows():

        st.write(f"**{row['process_name']}**")

        st.progress(int(row["progress"]) / 100)

        st.caption(
            f"{row['progress']}% | "
            f"상태: {row['status']} | "
            f"담당자: {row['manager']}"
        )


# ============================================================
# 13. 현재 진행상황
# ============================================================

elif menu == "🚧 현재진행상황":

    st.title("🚧 현재 진행상황")

    current = process_df[process_df["status"] == "진행중"]

    for index, row in current.iterrows():

        with st.container(border=True):

            st.subheader(f"🔨 {row['process_name']}")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric("진행률", f"{row['progress']}%")

            with col2:

                st.write(f"상태: {row['status']}")

            with col3:

                st.write(f"담당자: {row['manager']}")


# ============================================================
# 14. 문제상황
# ============================================================

elif menu == "⚠️ 문제상황":

    st.title("⚠️ 문제상황 관리")

    st.subheader("현재 발생한 문제")

    if issue_df.empty:

        st.success("현재 등록된 문제가 없습니다.")

    else:

        st.dataframe(issue_df, use_container_width=True, hide_index=True)

    st.divider()

    st.subheader("➕ 문제 등록")

    with st.form("issue_form"):

        process_df2 = get_processes()

        process_options = {
            f"{row['process_order']} - "
            f"{row['process_name']}": int(row["process_id"])
            for _, row in process_df2.iterrows()
        }

        selected_process = st.selectbox("발생 공정", list(process_options.keys()))

        issue_type = st.selectbox(
            "문제 유형",
            [
                "공정 지연",
                "자재 부족",
                "자재 입고 지연",
                "시공 불량",
                "설계 변경",
                "고객 요청",
                "안전 문제",
                "기타",
            ],
        )

        description = st.text_area("문제 내용")

        severity = st.selectbox("심각도", ["낮음", "중간", "높음", "긴급"])

        submit = st.form_submit_button("문제 등록")

        if submit:

            conn = get_connection()

            cursor = conn.cursor()

            cursor.execute(
                """

                INSERT INTO issue (

                    project_id,

                    process_id,

                    issue_type,

                    description,

                    severity,

                    status,

                    reported_date

                )

                VALUES (?, ?, ?, ?, ?, ?, ?)

            """,
                (
                    1,
                    process_options[selected_process],
                    issue_type,
                    description,
                    severity,
                    "미해결",
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                ),
            )

            conn.commit()

            conn.close()

            st.success("문제가 등록되었습니다.")

            st.rerun()


# ============================================================
# 15. 주문관리
# ============================================================

elif menu == "📦 주문관리":

    st.title("📦 주문관리")

    conn = get_connection()

    project_df = pd.read_sql_query(
        """

        SELECT

            project_id,

            project_name,

            client_name

        FROM project

        ORDER BY project_id

    """,
        conn,
    )

    order_df = pd.read_sql_query(
        """

        SELECT

            customer_order.order_id,

            customer_order.order_no,

            customer_order.customer_name,

            project.project_name,

            customer_order.order_date,

            customer_order.order_status

        FROM customer_order

        LEFT JOIN project

        ON customer_order.project_id =
           project.project_id

        ORDER BY customer_order.order_id DESC

    """,
        conn,
    )

    conn.close()

    st.subheader("📋 주문 목록")

    if order_df.empty:

        st.info("등록된 주문이 없습니다.")

    else:

        st.dataframe(order_df, use_container_width=True, hide_index=True)

    st.divider()

    st.subheader("➕ 신규 주문 등록")

    if project_df.empty:

        st.warning("먼저 프로젝트를 등록해야 합니다.")

    else:

        with st.form("order_form"):

            order_no = st.text_input("주문번호", placeholder="ORD-2026-001")

            customer_name = st.text_input("고객명")

            project_options = {
                f"{row['project_id']} - "
                f"{row['project_name']}": int(row["project_id"])
                for _, row in project_df.iterrows()
            }

            selected_project = st.selectbox("프로젝트", list(project_options.keys()))

            order_status = st.selectbox("주문 상태", ["접수", "진행중", "완료", "취소"])

            submit_order = st.form_submit_button("주문 등록")

            if submit_order:

                if not order_no:

                    st.error("주문번호를 입력하세요.")

                else:

                    try:

                        conn = get_connection()

                        cursor = conn.cursor()

                        cursor.execute(
                            """

                            INSERT INTO customer_order (

                                order_no,

                                project_id,

                                customer_name,

                                order_date,

                                order_status

                            )

                            VALUES (?, ?, ?, ?, ?)

                        """,
                            (
                                order_no,
                                project_options[selected_project],
                                customer_name,
                                datetime.now().strftime("%Y-%m-%d"),
                                order_status,
                            ),
                        )

                        conn.commit()

                        conn.close()

                        st.success("주문이 등록되었습니다.")

                        st.rerun()

                    except sqlite3.IntegrityError:

                        st.error("이미 존재하는 주문번호입니다.")


# ============================================================
# 16. 정방향 추적
# ============================================================

elif menu == "🔎 정방향 추적":

    st.title("🔎 정방향 추적")

    st.subheader("주문 → 프로젝트 → 자재 → 공정 → 불량 → 조치")

    # --------------------------------------------------------
    # 주문 조회
    # --------------------------------------------------------

    conn = get_connection()

    order_df = pd.read_sql_query(
        """

        SELECT

            customer_order.order_id,

            customer_order.order_no,

            customer_order.customer_name,

            customer_order.project_id,

            project.project_name,

            project.address,

            customer_order.order_date,

            customer_order.order_status

        FROM customer_order

        LEFT JOIN project

        ON customer_order.project_id =
           project.project_id

        ORDER BY customer_order.order_id DESC

    """,
        conn,
    )

    conn.close()

    if order_df.empty:

        st.warning("등록된 주문이 없습니다.")

        st.info("먼저 '📦 주문관리' 메뉴에서 주문을 등록하세요.")

    else:

        # ----------------------------------------------------
        # 주문 선택
        # ----------------------------------------------------

        order_options = {
            f"{row['order_no']} | "
            f"{row['customer_name']} | "
            f"{row['project_name']}": int(row["order_id"])
            for _, row in order_df.iterrows()
        }

        selected_order_text = st.selectbox(
            "🔍 추적할 주문을 선택하세요", list(order_options.keys())
        )

        selected_order_id = order_options[selected_order_text]

        selected_order = order_df[order_df["order_id"] == selected_order_id].iloc[0]

        st.divider()

        # ----------------------------------------------------
        # 주문 기본 정보
        # ----------------------------------------------------

        st.subheader("📦 ① 주문 정보")

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric("주문번호", selected_order["order_no"])

        with col2:

            st.metric("고객", selected_order["customer_name"])

        with col3:

            st.metric("프로젝트", selected_order["project_name"])

        with col4:

            st.metric("주문상태", selected_order["order_status"])

        st.caption(
            f"주소: {selected_order['address']} | "
            f"주문일: {selected_order['order_date']}"
        )

        st.divider()

        # ----------------------------------------------------
        # 자재 조회
        # ----------------------------------------------------

        st.subheader("🧱 ② 투입 자재")

        conn = get_connection()

        material_df = pd.read_sql_query(
            """

            SELECT

                material.material_id,

                material.material_name,

                material.planned_quantity,

                material.received_quantity,

                material.used_quantity,

                material.unit,

                material.status

            FROM material

            WHERE material.project_id = ?

            ORDER BY material.material_id

        """,
            conn,
            params=(int(selected_order["project_id"]),),
        )

        conn.close()

        if material_df.empty:

            st.info("등록된 자재가 없습니다.")

        else:

            st.dataframe(material_df, use_container_width=True, hide_index=True)

        st.divider()

        # ----------------------------------------------------
        # 공정 조회
        # ----------------------------------------------------

        st.subheader("🏗️ ③ 작업 공정")

        conn = get_connection()

        process_trace_df = pd.read_sql_query(
            """

            SELECT

                process_order AS 순서,

                process_name AS 공정,

                progress AS 진행률,

                status AS 상태,

                manager AS 담당자

            FROM process

            WHERE project_id = ?

            ORDER BY process_order

        """,
            conn,
            params=(int(selected_order["project_id"]),),
        )

        conn.close()

        if process_trace_df.empty:

            st.info("등록된 공정이 없습니다.")

        else:

            st.dataframe(process_trace_df, use_container_width=True, hide_index=True)

        st.divider()

        # ----------------------------------------------------
        # 불량 등록
        # ----------------------------------------------------

        st.subheader("⚠️ ④ 불량 등록")

        conn = get_connection()

        process_select_df = pd.read_sql_query(
            """

            SELECT

                process_id,

                process_name,

                process_order

            FROM process

            WHERE project_id = ?

            ORDER BY process_order

        """,
            conn,
            params=(int(selected_order["project_id"]),),
        )

        material_select_df = pd.read_sql_query(
            """

            SELECT

                material_id,

                material_name

            FROM material

            WHERE project_id = ?

            ORDER BY material_id

        """,
            conn,
            params=(int(selected_order["project_id"]),),
        )

        conn.close()

        if not process_select_df.empty:

            process_options = {
                f"{row['process_order']} - "
                f"{row['process_name']}": int(row["process_id"])
                for _, row in process_select_df.iterrows()
            }

            material_options = {"자재 선택 안 함": None}

            for _, row in material_select_df.iterrows():

                material_options[row["material_name"]] = int(row["material_id"])

            with st.form("defect_form"):

                selected_process = st.selectbox(
                    "불량 발생 공정", list(process_options.keys())
                )

                selected_material = st.selectbox(
                    "관련 자재", list(material_options.keys())
                )

                defect_type = st.selectbox(
                    "불량 유형",
                    [
                        "시공 불량",
                        "자재 불량",
                        "치수 오류",
                        "품질 문제",
                        "설계 오류",
                        "기타",
                    ],
                )

                defect_description = st.text_area(
                    "불량 내용", placeholder="예: 타일 3장이 들뜨고 균열 발생"
                )

                severity = st.selectbox("심각도", ["낮음", "중간", "높음", "긴급"])

                action = st.text_area(
                    "조치 내용", placeholder="예: 해당 구역 타일 제거 후 재시공"
                )

                defect_status = st.selectbox("조치 상태", ["미조치", "조치중", "해결"])

                submit_defect = st.form_submit_button("불량 등록")

                if submit_defect:

                    conn = get_connection()

                    cursor = conn.cursor()

                    cursor.execute(
                        """

                        INSERT INTO defect_trace (

                            order_id,

                            process_id,

                            material_id,

                            defect_type,

                            defect_description,

                            defect_date,

                            severity,

                            action,

                            status

                        )

                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

                    """,
                        (
                            selected_order_id,
                            process_options[selected_process],
                            material_options[selected_material],
                            defect_type,
                            defect_description,
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                            severity,
                            action,
                            defect_status,
                        ),
                    )

                    conn.commit()

                    conn.close()

                    st.success("불량 정보가 등록되었습니다.")

                    st.rerun()

        st.divider()

        # ----------------------------------------------------
        # 불량 추적 결과
        # ----------------------------------------------------

        st.subheader("🔴 ⑤ 불량 추적 결과")

        conn = get_connection()

        defect_df = pd.read_sql_query(
            """

            SELECT

                defect_trace.defect_id AS 번호,

                process.process_name AS 발생공정,

                material.material_name AS 관련자재,

                defect_trace.defect_type AS 불량유형,

                defect_trace.defect_description AS 불량내용,

                defect_trace.defect_date AS 발생일,

                defect_trace.severity AS 심각도,

                defect_trace.action AS 조치내용,

                defect_trace.status AS 조치상태

            FROM defect_trace

            LEFT JOIN process

            ON defect_trace.process_id =
               process.process_id

            LEFT JOIN material

            ON defect_trace.material_id =
               material.material_id

            WHERE defect_trace.order_id = ?

            ORDER BY defect_trace.defect_id DESC

        """,
            conn,
            params=(selected_order_id,),
        )

        conn.close()

        if defect_df.empty:

            st.success("현재 해당 주문에서 등록된 불량이 없습니다.")

        else:

            st.dataframe(defect_df, use_container_width=True, hide_index=True)

            st.divider()

            st.subheader("📌 추적 결과 요약")

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric("불량 발생 건수", f"{len(defect_df)}건")

            with col2:

                unresolved = len(defect_df[defect_df["조치상태"] != "해결"])

                st.metric("미해결 / 조치중", f"{unresolved}건")

            with col3:

                if unresolved == 0:

                    st.success("모든 불량 해결")

                else:

                    st.warning("조치가 필요한 불량 존재")
#dasddasd##@@#