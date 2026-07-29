#include <stdio.h>
#include<sqlite3.h>
int main()
{
   sqlite3 *db;
      char *errMsg = NULL;

     sqlite3_open("/home/smart/work/dbfiles/person.db", &db);
     
   const char *sql =
        "CREATE TABLE IF NOT EXISTS person ("
        "id INTEGER PRIMARY KEY,"
        "name TEXT NOT NULL,"
        "phone TEXT"
        ");";
       if (sqlite3_exec(db, sql,NULL, NULL, &errMsg) !=SQLITE_OK)
       {
         printf("테이블 생성 실패:%s\n", errMsg);
       }
       else{
        printf("테이블 생성 성공:\n");
       }
    return 0;
}