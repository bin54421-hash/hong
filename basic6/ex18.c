#include <stdio.h>




int main() 
{


  FILE *fp;
  int ary[10] ={13,10,13,13,10,13,10,13,10};    
    int res;
    fp=fopen("a.txt,"web");
    for(int i=0; i<10; i++){
    fputc(ary[i], fp);
   }
    fclose(fp);
    fp = fopen("a.txt","rt");
    while(1){
  return 0;
}