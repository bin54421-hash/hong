#include <stdio.h>
#include <sqlite3.h>

int main()
{
    sqlite3 *db;
    char *errMsg = NULL;
    sqlite3_open("/home/smart/work/dbfiles/person.db", &db);

    const char *sql =
        "INSERT INTO person VALUES"
        "(6,'Hong Gil Dong','010-1234-5678'),"
        "(7,'Lee Sun Shin','010-2345-6789'),"
        "(8,'Kim Yu Shin','010-3456-7890'),"
        "(9,'Park Ji Sung','010-4567-8901'),"
        "(10,'Choi Min Soo','010-5678-9012');";

    if (sqlite3_exec(db, sql, NULL, NULL, &errMsg) != SQLITE_OK)
    {
        printf("person 테이블 생성 실패! : %s\n", errMsg);
    }
    else
    {
        printf("person 테이블 생성 실패! :%s\n", errMsg);
    }

    sqlite3_exec(db, sql, NULL, NULL, &errMsg);

    return 0;
}