#include <stdio.h>

int main(int argc, char *argv[])

{
printf("전달된 갯수 : %d\n", argc-1);

    if(argc >=2)
    {
    printf("제품명 :");
for(int i=1; i<argc; i++){
    
        printf("%s", argv[1]);
}
}
printf("\n");


return 0;
}