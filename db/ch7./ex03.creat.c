#include <stdio.h>
#include <stdlib.h>
#include <sqlite3.h>

int main()
{
    sqlite3 *person_db;
    char *errMsg = NULL;

    char *path = "/home/smart/work/dbfiles/person.db";
    if (sqlite3_open(path, &person_db) != SQLITE_OK)
printf("DB파일 열기 실패\n);
exit(1);
}
char *query = "select id, name,phone from person";

if(sqlite3_prepare_v2()
    return 0;
}