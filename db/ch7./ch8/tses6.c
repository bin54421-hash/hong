#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sqlite3.h>

// [조건] 직원 구조체 정의
typedef struct {
    int emp_id;
    char name[20];
    char department[30];
    int is_present;
} Employee; // 요구사항의 Empl을 구조체 활용에 맞게 명칭 수정

// DB 및 테이블 초기화 함수
int init_database(sqlite3 **db) {
    int rc = sqlite3_open("attendance.db", db);
    if (rc != SQLITE_OK) {
        fprintf(stderr, "❌ 데이터베이스를 열 수 없습니다: %s\n", sqlite3_errmsg(*db));
        return rc;
    }

    // [조건] 테이블 스키마 생성
    const char *sql = "CREATE TABLE IF NOT EXISTS employee ("
                      "emp_id INTEGER PRIMARY KEY AUTOINCREMENT,"
                      "name TEXT NOT NULL,"
                      "department TEXT,"
                      "is_present INTEGER DEFAULT 0);";
    
    char *err_msg = 0;
    rc = sqlite3_exec(*db, sql, 0, 0, &err_msg);
    if (rc != SQLITE_OK) {
        fprintf(stderr, "❌ 테이블 생성 실패: %s\n", err_msg);
        sqlite3_free(err_msg);
    }
    return rc;
}

// 1. 신규 직원 등록 (SQLite 이용)
void register_employee(sqlite3 *db) {
    Employee emp;
    printf("\n[직원 등록]\n\n");
    printf("직원 이름 입력 : ");
    scanf("%s", emp.name);
    printf("부서 입력 : ");
    scanf("%s", emp.department);

    // SQL 인젝션 방지를 위한 정적 쿼리 바인딩 준비
    sqlite3_stmt *stmt;
    const char *sql = "INSERT INTO employee (name, department, is_present) VALUES (?, ?, 0);";
    
    if (sqlite3_prepare_v2(db, sql, -1, &stmt, 0) == SQLITE_OK) {
        sqlite3_bind_text(stmt, 1, emp.name, -1, SQLITE_TRANSIENT);
        sqlite3_bind_text(stmt, 2, emp.department, -1, SQLITE_TRANSIENT);
        
        if (sqlite3_step(stmt) == SQLITE_DONE) {
            printf("\n직원 등록이 완료되었습니다.\n");
        } else {
            printf("\n❌ 등록 실패: %s\n", sqlite3_errmsg(db));
        }
    }
    sqlite3_finalize(stmt);
}

// 2. 출근 처리
void check_attendance(sqlite3 *db) {
    int target_id;
    printf("\n[출근 처리]\n\n");
    printf("직원 번호 입력 : ");
    scanf("%d", &target_id);

    sqlite3_stmt *stmt;
    // 먼저 직원의 이름을 가져옴
    const char *select_sql = "SELECT name FROM employee WHERE emp_id = ?;";
    char emp_name[20] = "";

    if (sqlite3_prepare_v2(db, select_sql, -1, &stmt, 0) == SQLITE_OK) {
        sqlite3_bind_int(stmt, 1, target_id);
        if (sqlite3_step(stmt) == SQLITE_ROW) {
            strcpy(emp_name, (const char*)sqlite3_column_text(stmt, 0));
        }
    }
    sqlite3_finalize(stmt);

    if (strlen(emp_name) == 0) {
        printf("❌ 존재하지 않는 직원 번호입니다.\n");
        return;
    }

    // 출근 상태 업데이트 (is_present = 1)
    const char *update_sql = "UPDATE employee SET is_present = 1 WHERE emp_id = ?;";
    if (sqlite3_prepare_v2(db, update_sql, -1, &stmt, 0) == SQLITE_OK) {
        sqlite3_bind_int(stmt, 1, target_id);
        if (sqlite3_step(stmt) == SQLITE_DONE) {
            printf("\n%s 직원의 출근 처리가 완료되었습니다.\n", emp_name);
        }
    }
    sqlite3_finalize(stmt);
}

// 3, 4, 5번 통합 조회 함수 (조건별 분기)
void print_employees(sqlite3 *db, int mode) {
    sqlite3_stmt *stmt;
    const char *sql;

    // [조건] mode에 따른 WHERE 절 분기
    if (mode == 3) {
        printf("\n[출근 직원 조회]\n\n");
        printf("번호 이름 부서\n");
        printf("----------------------------\n");
        sql = "SELECT emp_id, name, department FROM employee WHERE is_present = 1;";
    } else if (mode == 4) {
        printf("\n[결근 직원 조회]\n\n");
        printf("번호 이름 부서\n");
        printf("----------------------------\n");
        sql = "SELECT emp_id, name, department FROM employee WHERE is_present = 0;";
    } else {
        printf("\n[전체 직원 조회]\n\n");
        printf("번호 이름 부서 출근상태\n");
        printf("----------------------------------------\n");
        sql = "SELECT emp_id, name, department, is_present FROM employee;";
    }

    if (sqlite3_prepare_v2(db, sql, -1, &stmt, 0) == SQLITE_OK) {
        while (sqlite3_step(stmt) == SQLITE_ROW) {
            int id = sqlite3_column_int(stmt, 0);
            const char *name = (const char*)sqlite3_column_text(stmt, 1);
            const char *dept = (const char*)sqlite3_column_text(stmt, 2);
            
            if (mode == 5) {
                int is_present = sqlite3_column_int(stmt, 3);
                printf("%d %s %s %s\n", id, name, dept, is_present ? "출근" : "결근");
            } else {
                printf("%d %s %s\n", id, name, dept);
            }
        }
    }
    sqlite3_finalize(stmt);
}

int main() {
    sqlite3 *db;
    int menu;

    if (init_database(&db) != SQLITE_OK) {
        return 1;
    }

    while (1) {
        // [조건] 메뉴 만들기
        printf("================================\n");
        printf("직원 근태관리 프로그램\n");
        printf("================================\n");
        printf("1. 신규 직원 등록\n");
        printf("2. 출근 처리\n");
        printf("3. 출근 직원 조회\n");
        printf("4. 결근 직원 조회\n");
        printf("5. 전체 직원 조회\n");
        printf("6. 종료\n");
        printf("--------------------------------\n");
        printf("메뉴 선택 : ");
        
        if (scanf("%d", &menu) != 1) {
            printf("❌ 숫자를 입력해주세요.\n\n");
            while (getchar() != '\n'); 
            continue;
        }

        // [조건] switch 만들기
        switch (menu) {
            case 1:
                register_employee(db);
                break;
            case 2:
                check_attendance(db);
                break;
            case 3:
            case 4:
            case 5:
                print_employees(db, menu);
                break;
            case 6:
                printf("프로그램을 종료합니다.\n");
                sqlite3_close(db);
                return 0;
            default:
                printf("❌ 잘못된 메뉴 선택입니다. 다시 선택해주세요.\n");
                break;
        }
        printf("\n");
    }

    sqlite3_close(db);
    return 0;
}