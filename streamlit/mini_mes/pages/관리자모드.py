import streamlit as st
import sqlite3
from pathlib import Path
import pandas as pd

# ============================================================
# 1. 페이지 설정
# ============================================================

st.set_page_config(page_title="관리자모드", page_icon="🔧", layout="wide")


# ============================================================
# 2. 경로 설정
# ============================================================

# mini_mes 폴더
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite 데이터베이스
DB_PATH = BASE_DIR / "sql" / "interior_mes.db"

# 문제 사진 저장 폴더
ISSUE_IMAGE_DIR = BASE_DIR / "uploads" / "issues"

# 폴더가 없으면 자동 생성
ISSUE_IMAGE_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# 3. 데이터베이스 연결
# ============================================================


def get_connection():

    conn = sqlite3.connect(DB_PATH)

    return conn


# ============================================================
# 4. 데이터베이스 테이블 생성
# ============================================================


def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    # --------------------------------------------------------
    # 프로젝트 테이블
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS project (

            project_id
            INTEGER
            PRIMARY KEY
            AUTOINCREMENT,

            project_name
            TEXT
            NOT NULL,

            client_name
            TEXT,

            address
            TEXT,

            start_date
            TEXT,

            end_date
            TEXT,

            status
            TEXT
            DEFAULT '진행중'

        )
    """)

    # --------------------------------------------------------
    # 작업공정 테이블
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS process (

            process_id
            INTEGER
            PRIMARY KEY
            AUTOINCREMENT,

            project_id
            INTEGER,

            process_name
            TEXT
            NOT NULL,

            process_order
            INTEGER,

            planned_start
            TEXT,

            planned_end
            TEXT,

            progress
            INTEGER
            DEFAULT 0,

            status
            TEXT
            DEFAULT '대기',

            manager
            TEXT

        )
    """)

    # --------------------------------------------------------
    # 문제상황 테이블
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issue (

            issue_id
            INTEGER
            PRIMARY KEY
            AUTOINCREMENT,

            project_id
            INTEGER,

            process_id
            INTEGER,

            issue_type
            TEXT,

            description
            TEXT,

            severity
            TEXT,

            status
            TEXT
            DEFAULT '미해결',

            reported_date
            TEXT,

            image_path
            TEXT

        )
    """)

    # --------------------------------------------------------
    # 기존 DB에 image_path가 없는 경우 자동 추가
    # --------------------------------------------------------

    try:

        cursor.execute("""
            ALTER TABLE issue
            ADD COLUMN image_path TEXT
        """)

    except sqlite3.OperationalError:

        # 이미 image_path가 존재하면 무시
        pass

    # --------------------------------------------------------
    # 자재 테이블
    # --------------------------------------------------------

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS material (

            material_id
            INTEGER
            PRIMARY KEY
            AUTOINCREMENT,

            project_id
            INTEGER,

            material_name
            TEXT,

            planned_quantity
            REAL,

            received_quantity
            REAL,

            used_quantity
            REAL,

            unit
            TEXT,

            status
            TEXT
            DEFAULT '정상'

        )
    """)

    conn.commit()

    conn.close()


# ============================================================
# 5. 테이블 생성 실행
# ============================================================

create_tables()


# ============================================================
# 6. 화면 제목
# ============================================================

st.title("🔧 관리자모드")

st.caption("인테리어 MES 현장 데이터를 등록하고 관리합니다.")


# ============================================================
# 7. 관리자 메뉴
# ============================================================

admin_menu = st.selectbox(
    "관리 기능 선택",
    [
        "🏠 프로젝트 등록",
        "🏗️ 작업공정 등록",
        "⚠️ 문제상황 등록",
        "📦 자재 등록",
        "📋 등록 데이터 조회",
    ],
)


# ============================================================
# 8. 프로젝트 등록
# ============================================================

if admin_menu == "🏠 프로젝트 등록":

    st.header("🏠 프로젝트 등록")

    with st.form("project_form"):

        project_name = st.text_input("현장명", placeholder="예: 부산 아파트 인테리어")

        client_name = st.text_input("고객명", placeholder="예: 홍길동")

        address = st.text_input("현장 주소", placeholder="예: 부산광역시 ○○구 ○○동")

        col1, col2 = st.columns(2)

        with col1:

            start_date = st.date_input("공사 시작일")

        with col2:

            end_date = st.date_input("공사 종료 예정일")

        status = st.selectbox("프로젝트 상태", ["준비중", "진행중", "공사완료", "중단"])

        submit = st.form_submit_button("프로젝트 등록", use_container_width=True)

        if submit:

            if not project_name.strip():

                st.error("현장명을 입력해주세요.")

            else:

                conn = get_connection()

                cursor = conn.cursor()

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
                        project_name,
                        client_name,
                        address,
                        str(start_date),
                        str(end_date),
                        status,
                    ),
                )

                conn.commit()

                conn.close()

                st.success("프로젝트가 등록되었습니다.")

                st.rerun()


# ============================================================
# 9. 작업공정 등록
# ============================================================

elif admin_menu == "🏗️ 작업공정 등록":

    st.header("🏗️ 작업공정 등록")

    # 프로젝트 조회
    conn = get_connection()

    projects = pd.read_sql_query(
        """

        SELECT

            project_id,

            project_name

        FROM project

        ORDER BY project_id DESC

        """,
        conn,
    )

    conn.close()

    if projects.empty:

        st.warning("먼저 프로젝트를 등록해주세요.")

    else:

        project_options = dict(zip(projects["project_name"], projects["project_id"]))

        with st.form("process_form"):

            project_name = st.selectbox("프로젝트 선택", list(project_options.keys()))

            process_name = st.text_input("공정명", placeholder="예: 목공")

            col1, col2 = st.columns(2)

            with col1:

                process_order = st.number_input("공정 순서", min_value=1, value=1)

            with col2:

                progress = st.slider(
                    "현재 공정률 (%)", min_value=0, max_value=100, value=0
                )

            col3, col4 = st.columns(2)

            with col3:

                planned_start = st.date_input("예정 시작일")

            with col4:

                planned_end = st.date_input("예정 종료일")

            status = st.selectbox("공정 상태", ["대기", "진행중", "지연", "완료"])

            manager = st.text_input("담당자", placeholder="예: 홍길동")

            submit = st.form_submit_button("공정 등록", use_container_width=True)

            if submit:

                if not process_name.strip():

                    st.error("공정명을 입력해주세요.")

                else:

                    conn = get_connection()

                    cursor = conn.cursor()

                    cursor.execute(
                        """

                        INSERT INTO process (

                            project_id,

                            process_name,

                            process_order,

                            planned_start,

                            planned_end,

                            progress,

                            status,

                            manager

                        )

                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)

                    """,
                        (
                            project_options[project_name],
                            process_name,
                            process_order,
                            str(planned_start),
                            str(planned_end),
                            progress,
                            status,
                            manager,
                        ),
                    )

                    conn.commit()

                    conn.close()

                    st.success("작업공정이 등록되었습니다.")

                    st.rerun()


# ============================================================
# 10. 문제상황 등록
# ============================================================

elif admin_menu == "⚠️ 문제상황 등록":

    st.header("⚠️ 문제상황 등록")

    st.info("현장에서 발생한 문제를 등록하고 " "문제 상황 사진을 첨부할 수 있습니다.")

    # --------------------------------------------------------
    # 프로젝트 목록
    # --------------------------------------------------------

    conn = get_connection()

    projects = pd.read_sql_query(
        """

        SELECT

            project_id,

            project_name

        FROM project

        ORDER BY project_id DESC

        """,
        conn,
    )

    conn.close()

    if projects.empty:

        st.warning("먼저 프로젝트를 등록해주세요.")

    else:

        project_options = dict(zip(projects["project_name"], projects["project_id"]))

        # ----------------------------------------------------
        # 문제 등록 폼
        # ----------------------------------------------------

        with st.form("issue_form"):

            # 프로젝트 선택
            project_name = st.selectbox("프로젝트", list(project_options.keys()))

            project_id = project_options[project_name]

            # ------------------------------------------------
            # 공정 목록 조회
            # ------------------------------------------------

            conn = get_connection()

            process_df = pd.read_sql_query(
                """

                SELECT

                    process_id,

                    process_name

                FROM process

                WHERE project_id = ?

                ORDER BY process_order

                """,
                conn,
                params=(project_id,),
            )

            conn.close()

            if not process_df.empty:

                process_options = dict(
                    zip(process_df["process_name"], process_df["process_id"])
                )

                process_name = st.selectbox(
                    "문제가 발생한 공정", list(process_options.keys())
                )

                process_id = process_options[process_name]

            else:

                st.warning("이 프로젝트에 등록된 " "작업공정이 없습니다.")

                process_id = None

            # ------------------------------------------------
            # 문제 유형
            # ------------------------------------------------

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

            # ------------------------------------------------
            # 문제 내용
            # ------------------------------------------------

            description = st.text_area(
                "문제 내용",
                placeholder=(
                    "발생한 문제를 자세히 입력하세요.\n"
                    "예: 전기 배선 작업 중 "
                    "벽체 내부 배관과 간섭 발생"
                ),
                height=150,
            )

            # ------------------------------------------------
            # 심각도
            # ------------------------------------------------

            severity = st.selectbox("심각도", ["낮음", "중간", "높음", "긴급"])

            # ------------------------------------------------
            # 처리 상태
            # ------------------------------------------------

            status = st.selectbox("문제 처리 상태", ["미해결", "처리중", "해결"])

            # ------------------------------------------------
            # 사진 업로드
            # ------------------------------------------------

            st.subheader("📷 문제 현장 사진")

            uploaded_image = st.file_uploader(
                "문제 상황 사진을 선택하세요", type=["jpg", "jpeg", "png", "webp"]
            )

            # ------------------------------------------------
            # 사진 미리보기
            # ------------------------------------------------

            if uploaded_image is not None:

                st.image(
                    uploaded_image,
                    caption="등록할 문제 현장 사진",
                    use_container_width=True,
                )

            # ------------------------------------------------
            # 등록 버튼
            # ------------------------------------------------

            submit = st.form_submit_button(
                "⚠️ 문제 상황 등록", use_container_width=True
            )

            # ------------------------------------------------
            # 등록 실행
            # ------------------------------------------------

            if submit:

                # 문제 내용 확인
                if not description.strip():

                    st.error("문제 내용을 입력해주세요.")

                else:

                    conn = get_connection()

                    cursor = conn.cursor()

                    # ----------------------------------------
                    # 문제 등록
                    # ----------------------------------------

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

                        VALUES (

                            ?,

                            ?,

                            ?,

                            ?,

                            ?,

                            ?,

                            datetime('now')

                        )

                    """,
                        (
                            project_id,
                            process_id,
                            issue_type,
                            description,
                            severity,
                            status,
                        ),
                    )

                    # 등록된 문제 번호
                    issue_id = cursor.lastrowid

                    # ----------------------------------------
                    # 사진 저장
                    # ----------------------------------------

                    image_path = None

                    if uploaded_image is not None:

                        # 파일 확장자
                        extension = Path(uploaded_image.name).suffix.lower()

                        # 파일 이름
                        image_filename = f"issue_" f"{issue_id}" f"{extension}"

                        # 실제 파일 경로
                        image_file_path = ISSUE_IMAGE_DIR / image_filename

                        # 이미지 저장
                        with open(image_file_path, "wb") as file:

                            file.write(uploaded_image.getbuffer())

                        # DB 저장용 상대 경로
                        image_path = "uploads/issues/" f"{image_filename}"

                        # DB에 이미지 경로 저장
                        cursor.execute(
                            """

                            UPDATE issue

                            SET image_path = ?

                            WHERE issue_id = ?

                        """,
                            (image_path, issue_id),
                        )

                    # ----------------------------------------
                    # 최종 저장
                    # ----------------------------------------

                    conn.commit()

                    conn.close()

                    st.success(f"문제 상황 #{issue_id}가 " "등록되었습니다.")

                    if uploaded_image is not None:

                        st.success("📷 현장 사진도 " "정상적으로 저장되었습니다.")

                    st.rerun()


# ============================================================
# 11. 자재 등록
# ============================================================

elif admin_menu == "📦 자재 등록":

    st.header("📦 자재 등록")

    with st.form("material_form"):

        material_name = st.text_input("자재명", placeholder="예: 타일 600x600")

        col1, col2 = st.columns(2)

        with col1:

            planned_quantity = st.number_input("계획 수량", min_value=0.0, value=0.0)

        with col2:

            received_quantity = st.number_input("입고 수량", min_value=0.0, value=0.0)

        used_quantity = st.number_input("사용 수량", min_value=0.0, value=0.0)

        unit = st.text_input("단위", placeholder="예: EA, BOX, m²")

        status = st.selectbox("자재 상태", ["정상", "부족", "입고예정", "품절"])

        submit = st.form_submit_button("📦 자재 등록", use_container_width=True)

        if submit:

            if not material_name.strip():

                st.error("자재명을 입력해주세요.")

            else:

                conn = get_connection()

                cursor = conn.cursor()

                cursor.execute(
                    """

                    INSERT INTO material (

                        project_id,

                        material_name,

                        planned_quantity,

                        received_quantity,

                        used_quantity,

                        unit,

                        status

                    )

                    VALUES (?, ?, ?, ?, ?, ?, ?)

                """,
                    (
                        1,
                        material_name,
                        planned_quantity,
                        received_quantity,
                        used_quantity,
                        unit,
                        status,
                    ),
                )

                conn.commit()

                conn.close()

                st.success("자재가 등록되었습니다.")

                st.rerun()


# ============================================================
# 12. 등록 데이터 조회
# ============================================================

elif admin_menu == "📋 등록 데이터 조회":

    st.header("📋 등록 데이터 조회")

    tab1, tab2, tab3, tab4 = st.tabs(
        ["🏠 프로젝트", "🏗️ 작업공정", "⚠️ 문제상황", "📦 자재"]
    )

    # ========================================================
    # 프로젝트
    # ========================================================

    with tab1:

        conn = get_connection()

        df = pd.read_sql_query(
            """

            SELECT *

            FROM project

            ORDER BY project_id DESC

            """,
            conn,
        )

        conn.close()

        st.dataframe(df, use_container_width=True, hide_index=True)

    # ========================================================
    # 작업공정
    # ========================================================

    with tab2:

        conn = get_connection()

        df = pd.read_sql_query(
            """

            SELECT *

            FROM process

            ORDER BY process_order

            """,
            conn,
        )

        conn.close()

        st.dataframe(df, use_container_width=True, hide_index=True)

    # ========================================================
    # 문제상황 + 사진
    # ========================================================

    with tab3:

        st.subheader("⚠️ 문제상황 목록")

        conn = get_connection()

        df = pd.read_sql_query(
            """

            SELECT

                issue.issue_id,

                project.project_name,

                process.process_name,

                issue.issue_type,

                issue.description,

                issue.severity,

                issue.status,

                issue.reported_date,

                issue.image_path

            FROM issue

            LEFT JOIN project

            ON issue.project_id =
               project.project_id

            LEFT JOIN process

            ON issue.process_id =
               process.process_id

            ORDER BY issue.issue_id DESC

            """,
            conn,
        )

        conn.close()

        if df.empty:

            st.info("등록된 문제 상황이 없습니다.")

        else:

            for _, row in df.iterrows():

                # 문제 제목
                title = (
                    f"#{row['issue_id']} | "
                    f"{row['issue_type']} | "
                    f"{row['severity']}"
                )

                with st.expander(title):

                    col1, col2 = st.columns([2, 1])

                    # ------------------------------------
                    # 문제 정보
                    # ------------------------------------

                    with col1:

                        st.write(f"**프로젝트:** " f"{row['project_name']}")

                        st.write(f"**발생 공정:** " f"{row['process_name']}")

                        st.write(f"**문제 유형:** " f"{row['issue_type']}")

                        st.write(f"**심각도:** " f"{row['severity']}")

                        st.write(f"**처리 상태:** " f"{row['status']}")

                        st.write(f"**문제 내용:**\n\n" f"{row['description']}")

                        st.write(f"**등록일:** " f"{row['reported_date']}")

                    # ------------------------------------
                    # 문제 사진
                    # ------------------------------------

                    with col2:

                        if (
                            pd.notna(row["image_path"])
                            and str(row["image_path"]).strip() != ""
                        ):

                            image_path = str(row["image_path"]).strip()

                            image_full_path = BASE_DIR / image_path

                            if image_full_path.exists():

                                st.image(
                                    str(image_full_path),
                                    caption="📷 문제 현장 사진",
                                    use_container_width=True,
                                )

                            else:

                                st.warning(
                                    f"사진 파일을 찾을 수 없습니다.\n\n"
                                    f"경로: {image_full_path}"
                                )

                        else:

                            st.info("📷 등록된 사진이 없습니다.")

    # ========================================================
    # 자재
    # ========================================================

    with tab4:

        conn = get_connection()

        df = pd.read_sql_query(
            """

            SELECT *

            FROM material

            ORDER BY material_id DESC

            """,
            conn,
        )

        conn.close()

        st.dataframe(df, use_container_width=True, hide_index=True)
#zsd