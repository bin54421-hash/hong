#include <sqlite3.h>
#include <iostream>
#include <limits>
#include <string>

int main()
{
    sqlite3 *db = nullptr;

    std::string name;
    int age = 0;
    std::string email;

    std::cout << "이름을 입력하세요: ";
    std::getline(std::cin, name);

    std::cout << "나이를 입력하세요: ";
    std::cin >> age;

    std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');

    std::cout << "이메일을 입력하세요: ";
    std::getline(std::cin, email);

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

    // UPDATE OR REPLACE 구문 사용
    const char *sql = "UPDATE OR REPLACE student SET age = ?, email = ? WHERE name = ?";
    sqlite3_stmt *stmt = nullptr;

    if (sqlite3_prepare_v2(db, sql, -1, &stmt, nullptr) != SQLITE_OK)
    {
        std::cerr << "SQL 준비 실패: " << sqlite3_errmsg(db) << '\n';
        sqlite3_close(db);
        return 1;
    }

    const char *check_sql = "SELECT 1 FROM student WHERE email = ? AND name != ?";
    sqlite3_stmt *check_stmt = nullptr;

    if (sqlite3_prepare_v2(db, check_sql, -1, &check_stmt, nullptr) != SQLITE_OK)
    {
        std::cerr << "이메일 중복 확인 실패: " << sqlite3_errmsg(db) << '\n';
        sqlite3_finalize(stmt);
        sqlite3_close(db);
        return 1;
    }

    sqlite3_bind_text(check_stmt, 1, email.c_str(), -1, SQLITE_TRANSIENT);
    sqlite3_bind_text(check_stmt, 2, name.c_str(), -1, SQLITE_TRANSIENT);

    int check_step_rc = sqlite3_step(check_stmt);
    bool email_exists = (check_step_rc == SQLITE_ROW);
    sqlite3_finalize(check_stmt);

    if (email_exists)
    {
        std::cerr << "업데이트 실패: 입력한 이메일은 이미 다른 학생이 사용 중입니다.\n";
        sqlite3_finalize(stmt);
        sqlite3_close(db);
        return 1;
    }

    sqlite3_bind_int(stmt, 1, age);
    sqlite3_bind_text(stmt, 2, email.c_str(), -1, SQLITE_TRANSIENT);
    sqlite3_bind_text(stmt, 3, name.c_str(), -1, SQLITE_TRANSIENT);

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