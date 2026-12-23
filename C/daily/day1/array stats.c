#include <stdio.h>

void array_stats(int len);

int main(void){
    array_stats(5);

    return 0;
}

void array_stats(int len){
    int a[len];
    int max;
    int min;

    for (int i = (len - 1); i >= 0; i--){
        printf("Enter an integer: ");

        if (scanf("%d", &a[i]) != 1){
            puts("ValueError");
            return;
        }/*创建倒序数组元素*/

        if ( i == (len - 1) ){
            min = a[i];
            max = a[i];
        }/*最值占位*/

        if (a[i] >= max){
            max = a[i];
        }/*判断最大值*/

        if (a[i] <= min){
            min = a[i];
        }/*判断最小值*/

    }

    for (int i = 0; i < len; i++){
        printf("%d ", a[i]);
    }/*打印结果*/
    
    printf("\nmax: %d, min: %d", max, min);
}