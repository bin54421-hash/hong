#include <stdio.h>

struct list
{
    int num;
    struct list *next;
};
int main()
{ 
struct list a = { 10,  NULL };
struct list b = {10, NULL};
struct list c = {10, NULL};
struct list *head = NULL;
struct list *current = NULL;

head = &a;
a.next = &b;
b.next = &c;
current = head;

while (current != NULL)

{
}
return 0;
}