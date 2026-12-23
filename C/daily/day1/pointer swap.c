#include <stdio.h>

void swap(int *px, int *py);

int main(void){
    int x;
    int y;

    puts("Enter two integers to swap them: \n");

    if (scanf("%d %d", &x, &y) != 2){
        printf("ValueError");
        return 1;
    }

    swap(&x, &y);

    printf("swapped: %d, %d", x, y);

    return 0;
}

void swap(int *px, int *py){
    int tmp = *px;/*中间变量*/

    *px = *py;
    *py = tmp;
}