#include <stdio.h>

int main(void){
    int n;

    if (scanf("Enter an integer to judge its form: %d", &n) != 1){
        puts("ValueError");
        return 1;
    }

    if (n > 0){
        puts("positive");
    }else if (n == 0){
        puts("zero");
    }else{
        puts("negative");
    }

    return 0;
}