import os
import sqlite3

def init_db():
    db_path = "/home/work/db/dbfiles/person.db"
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS friends (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    return conn

def main():
    conn = init_db()
    cursor = conn.cursor()
    
    while True:
        print("\n--- 친구 관리 프로그램 ---")
        print("1. 친구리스트출력")
        print("2. 친구추가")
        print("3. 친구삭제")
        print("4. 이름변경")
        print("9. 종료")
        
        menu = input("메뉴를 선택하세요: ").strip()
        
        if menu == '1':
            cursor.execute("SELECT id, name FROM friends")
            friends = cursor.fetchall()
            
            print("\n[친구 목록]")
            if not friends:
                print("등록된 친구가 없습니다.")
            else:
                for friend in friends:
                    print(f"ID: {friend[0]} | 이름: {friend[1]}")
                    
        elif menu == '2':
            name = input("이름을 입력하세요: ").strip()
            if name:
                cursor.execute("INSERT INTO friends (name) VALUES (?)", (name,))
                conn.commit()
                print(f"'{name}' 친구가 추가되었습니다.")
            else:
                print("이름을 올바르게 입력해주세요.")
                
        elif menu == '3':
            name = input("이름을 입력하세요: ").strip()
            cursor.execute("SELECT * FROM friends WHERE name = ?", (name,))
            if cursor.fetchone():
                cursor.execute("DELETE FROM friends WHERE name = ?", (name,))
                conn.commit()
                print(f"'{name}' 친구가 삭제되었습니다.")
            else:
                print("존재하지 않는 이름입니다.")
                
        elif menu == '4':
            old_name = input("변경할 친구의 이름을 입력하세요: ").strip()
            cursor.execute("SELECT * FROM friends WHERE name = ?", (old_name,))
            
            if cursor.fetchone():
                new_name = input("새로운 이름을 입력하세요: ").strip()
                if new_name:
                    cursor.execute("UPDATE friends SET name = ? WHERE name = ?", (new_name, old_name))
                    conn.commit()
                    print(f"'{old_name}'이(가) '{new_name}'(으)로 변경되었습니다.")
                else:
                    print("올바른 이름을 입력해주세요.")
            else:
                print("존재하지 않는 이름입니다.")
                
        elif menu == '9':
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 선택입니다. 다시 선택해주세요.")
            
    conn.close()

if __name__ == "__main__":
    main()