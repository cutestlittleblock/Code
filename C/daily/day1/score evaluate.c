#include <stdio.h>

int main(void){

    float score;
    puts("Enter the score: ");

    if (scanf("%f", &score) != 1){
        puts("Invalid score!");
        return 1;
    }

    if (score == -2){
        puts("Exam paper missing");
    }else if (score == -1){
        puts("Cheated");
    }else if (score >= 0 && score < 60){
        puts("C-");
    }else if (score >= 60 && score < 70){
        puts("C");
    }else if (score >= 70 && score < 80){
        puts("B");
    }else if (score >= 80 && score < 90){
        puts("A");
    }else if (score >= 90 && score <= 100){
        puts("A+");
    }else{
        puts("Invalid score!");
    }

    return 0;

}