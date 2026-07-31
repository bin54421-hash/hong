#include <sqlite3.h>
#include <iostream>
#include <limits>
#include <string>

int main()
{
    sqlite3 *db = nullptr;

    std::string name;

    std::cout << "삭제할 학생 이름을 입력하세요: ";
    std::getline(std::cin, name);

    int rc = sqlite3_open("student.db", &db);

    if (rc != SQLITE_OK)
    {
        std::cerr << "데이터베이스 연결 실패: "
                  << sqlite3_errstr(rc) << '\n';
        if (db)
            sqlite3_close(db);
        return 1;
    }

    std::cout << "데이터베이스 연결 성공\n";

    const char *sql = "DELETE FROM student WHERE name = ?";
    sqlite3_stmt *stmt = nullptr;

    if (sqlite3_prepare_v2(db, sql, -1, &stmt, nullptr) != SQLITE_OK)
    {
        std::cerr << "SQL 준비 실패: " << sqlite3_errmsg(db) << '\n';
        sqlite3_close(db);
        return 1;
    }

    sqlite3_bind_text(stmt, 1, name.c_str(), -1, SQLITE_TRANSIENT);

    int step_rc = sqlite3_step(stmt);
    if (step_rc != SQLITE_DONE)
    {
        std::cerr << "삭제 실행 실패: " << sqlite3_errmsg(db) << '\n';
    }
    else
    {
        int deleted_rows = sqlite3_changes(db);
        if (deleted_rows > 0)
        {
            std::cout << "삭제 성공! (삭제된 행 수: " << deleted_rows << ")\n";
        }
        else
        {
            std::cout << "경고: '" << name << "'이라는 이름을 가진 데이터가 없습니다.\n";
        }
    }

    sqlite3_finalize(stmt);
    sqlite3_close(db);

    std::cout << "처리 완료\n";
    return 0;
}

int old_main()
{
    sqlite3 *db = nullptr;

    int rc = sqlite3_open("student.db", &db);

    if (rc != SQLITE_OK)
    {
        std::cerr << "데이터베이스 연결 실패: "
                  << sqlite3_errmsg(db) << '\n';
        if (db)
            sqlite3_close(db);
        return 1;
    }

    std::cout << "데이터베이스 연결 성공\n";

    const char *sql = "UPDATE student SET age = ?, email = ? WHERE name = ?";
    sqlite3_stmt *stmt = nullptr;

    if (sqlite3_prepare_v2(db, sql, -1, &stmt, nullptr) != SQLITE_OK)
    {
        std::cerr << "SQL 준비 실패: " << sqlite3_errmsg(db) << '\n';
        sqlite3_close(db);
        return 1;
    }

    int step_rc = sqlite3_step(stmt);
    if (step_rc != SQLITE_DONE)
    {
        std::cerr << "업데이트 실행 실패: " << sqlite3_errmsg(db) << '\n';
    }
    else
    {
        int updated_rows = sqlite3_changes(db);
        if (updated_rows > 0)
        {
            std::cout << "업데이트 성공! (변경된 행 수: " << updated_rows << ")\n";
        }
        else
        {
            std::cout << "경고: '홍성빈'이라는 이름을 가진 데이터가 없습니다.\n";
        }
    }

    sqlite3_finalize(stmt);
    sqlite3_close(db);

    std::cout << "처리 완료\n";
    return 0;
}