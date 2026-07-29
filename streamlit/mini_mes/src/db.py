from pathlib import Path
import sqlite3
import pandas as pd


# 프로젝트 루트 폴더
BASE_DIR = Path(__file__).resolve().parent.parent

# SQLite DB 위치
DB_PATH = BASE_DIR / "sql" / "mini_mes.db"


def database_exists() -> bool:
    """
    데이터베이스 파일이 존재하는지 확인
    """
    return DB_PATH.exists()


def get_connection() -> sqlite3.Connection:
    """
    SQLite 데이터베이스 연결
    """

    if not database_exists():
        raise FileNotFoundError(
            f"SQLite 데이터베이스 파일을 찾을 수 없습니다: {DB_PATH}"
        )

    connection = sqlite3.connect(DB_PATH)

    # Row 형태로 결과 반환
    connection.row_factory = sqlite3.Row

    # 외래키 활성화
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def fetch_dataframe(
    sql: str,
    params: tuple = ()
) -> pd.DataFrame:

    """
    SELECT 결과를 DataFrame으로 반환
    """

    with get_connection() as connection:

        return pd.read_sql_query(
            sql,
            connection,
            params=params
        )


def fetch_one(
    sql: str,
    params: tuple = ()
) -> sqlite3.Row | None:

    """
    SELECT 결과 한 건 반환
    """

    with get_connection() as connection:

        cursor = connection.execute(
            sql,
            params
        )

        return cursor.fetchone()


def fetch_all(
    sql: str,
    params: tuple = ()
) -> list[sqlite3.Row]:

    """
    SELECT 결과 여러 건 반환
    """

    with get_connection() as connection:

        cursor = connection.execute(
            sql,
            params
        )

        return cursor.fetchall()


def execute(
    sql: str,
    params: tuple = ()
):

    """
    INSERT / UPDATE / DELETE 실행
    """

    with get_connection() as connection:

        cursor = connection.execute(
            sql,
            params
        )

        connection.commit()

        return cursor.lastrowid


def execute_many(
    sql: str,
    data: list[tuple]
):

    """
    여러 건 INSERT
    """

    with get_connection() as connection:

        connection.executemany(
            sql,
            data
        )

        connection.commit()