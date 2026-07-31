#include <sqlite3.h>
#include <iostream>

int main()
{
    sqlite3 *db = nullptr;
    char *error = nullptr;

    // 1. 데이터베이스 열기
    int rc = sqlite3_open("student.db", &db);

    if (rc != SQLITE_OK)
    {
        std::cerr << "데이터베이스 연결 실패: "
                  << sqlite3_errmsg(db) << '\n';

        sqlite3_close(db);
        return 1;
    }

    std::cout << "데이터베이스 연결 성공\n";

    const char *sql = "INSERT INTO student(name, age, email) VALUES (?, ?, ?)";
    sqlite3_stmt *stmt = nullptr;

    if (sqlite3_prepare_v2(db, sql, -1, &stmt, nullptr) != SQLITE_OK)
    {
        std::cerr << sqlite3_errmsg(db) << '\n';
        return 1;
    }
    sqlite3_bind_text(stmt, 1, "김민수", -1, SQLITE_TRANSIENT);
    sqlite3_bind_int(stmt, 2, 20);
    sqlite3_bind_text(stmt, 3, "minsu@example.comm", -1, SQLITE_TRANSIENT);

    if (sqlite3_step(stmt) != SQLITE_DONE)
        std::cerr << sqlite3_errmsg(db) << '\n';
    std::cout << "삽입쿼리성공!!"<<std::endl;

    sqlite3_finalize(stmt);
    std::cout << "student 테이블 생성 성공\n";

    // 4. 데이터베이스 닫기
    sqlite3_close(db);

    return 0;
}