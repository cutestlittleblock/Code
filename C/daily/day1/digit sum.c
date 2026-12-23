#include <stdio.h>
int digit_sum(int n);

/*   functionblock   */

int main(void){
    int n;
    puts("Enter a normal number: ");

    if (scanf("%d", &n) != 1){
        puts("ValueError");
        return 1;
    }

    int answer = digit_sum(n);

    printf("%d", answer);

    return 0;
}

/*   functionblock   */

int digit_sum(int n){
    int answer = 0;

    while (n != 0){
        answer += n % 10;
        n /= 10;
    }

    return answer;

}

/*   functionblock   */