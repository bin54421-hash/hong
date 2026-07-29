import sqlite3

conn = None

try:
    # 데이터베이스 연결
    conn = sqlite3.connect("/home/smart/work/dbfiles/test2.db")
    cursor = conn.cursor()

    # 1. 테이블 생성 (IF NOT EXISTS 추가로 이미 존재할 때의 에러 방지)
    sql = """
    CREATE TABLE IF NOT EXISTS Customers (
        customer_id INTEGER PRIMARY KEY,
        name TEXT
    );
    """
    cursor.execute(sql)
    conn.commit()  # 테이블 생성 반영
    print("Customers 테이블 생성 확인 완료")

    # 2. 데이터 삽입 (기존 데이터와 충돌을 피하기 위해 INSERT OR IGNORE 권장)
    insert_sql = """
    INSERT OR IGNORE INTO Customers VALUES
    (1, 'Kim'),
    (2, 'Lee');
    """
    cursor.execute(insert_sql)
    conn.commit()  # ⭐ 데이터 삽입을 실제로 DB에 반영!
    print("데이터 입력 완료")

except sqlite3.Error as e:
    print("데이터베이스 작업 실패 :", e)

finally:
    # 데이터베이스 닫기
    if conn:
        conn.close()