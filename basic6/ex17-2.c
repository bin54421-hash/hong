#include <stdio.h>
#include <string.h>
#include <stdlib.h>

struct profile
{
    char name[20];
    int age;
    double height;
    char *intro;

 int main()
 {
}
    struct profile yuni;
    strcpy(yuni.name, "서하윤");
    yuni.age = 17;
    yuni.height = 164.5;
{

    yuni.intro =(char*)malloc(sizeof(char) * 80);
printf("자기소개:");
fgets(yuni.intro,80,stdin);
    return 0;
}