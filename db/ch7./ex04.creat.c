#include <stdio.h>
#include <stdlib.h>

// 회원 구조체
typedef struct
{
    int id;
    char gender[10];
    char name[30];
    char address[100];
    char phone[20];
    char startDate[20];
    char endDate[20];
    int payment;
} Member;

// 함수 선언
void menu();
void insertMember();
void searchMember();
void updateMember();
void deleteMember();
void statistics();

int main()
{
    int choice;

    while (1)
    {
        menu();
        scanf("%d", &choice);

        switch (choice)
        {
        case 1:
            insertMember();
            break;

        case 2:
            searchMember();
            break;

        case 3:
            updateMember();
            break;

        case 4:
            deleteMember();
            break;

        case 5:
            statistics();
            break;

        case 0:
            printf("\n프로그램을 종료합니다.\n");
            return 0;

        default:
            printf("\n잘못된 메뉴입니다.\n");
        }
    }

    return 0;
}

// 메뉴 출력
void menu()
{
    printf("\n=========================================\n");
    printf("      헬스장 회원관리 프로그램\n");
    printf("=========================================\n");
    printf("1. 회원 등록\n");
    printf("2. 회원 조회\n");
    printf("3. 회원 수정\n");
    printf("4. 회원 삭제\n");
    printf("5. 회원 통계\n");
    printf("0. 프로그램 종료\n");
    printf("=========================================\n");
    printf("메뉴 선택 : ");
}

// 회원 등록
void insertMember()
{
    printf("\n[회원 등록 기능]\n");
}

// 회원 조회
void searchMember()
{
    printf("\n[회원 조회 기능]\n");
}

// 회원 수정
void updateMember()
{
    printf("\n[회원 수정 기능]\n");
}

// 회원 삭제
void deleteMember()
{
    printf("\n[회원 삭제 기능]\n");
}

// 회원 통계
void statistics()
{
    printf("\n[회원 통계 기능]\n");
}