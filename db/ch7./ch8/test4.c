#include <stdio.h>
#include<sqlite3.h>
#include<stdlib.h>

typedef struct {
int emp_id;
char name[20];
char department[30];
int is_present;
} Empl;


int main()
{
    printf("================================\n");
    printf("직원 근태관리 프로그램\n");
    printf("================================\n");
    printf("1. 직원 등록\n");
    printf("2. 출근 체크\n");
    printf("3. 출근 직원 조회\n");
    printf("4. 결근 직원 조회\n");
    printf("5. 전체 직원 조회\n");
    printf("6. 종료\n");
    printf("--------------------------------\n");
    printf("메뉴 선택 : ");

    
    return 0;
}