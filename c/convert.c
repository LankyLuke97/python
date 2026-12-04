#include <stdio.h>

int main() {
    float fahr, celsius;
    float lower, upper, step;

    lower = 0;
    upper = 300;
    step = 20;

    fahr = lower;
    printf("Fahrenheit | Celsius\n");
    printf("--------------------\n");

    while (fahr <= upper) {
        celsius = (5.0/9.0) * (fahr-32.0);
        printf("%10.0f | %7.1f\n", fahr, celsius);
        fahr = fahr + step;
    }
    
    lower = 0;
    upper = 300;
    step = 20;

    celsius = lower;
    printf("\nCelsius | Fahrenheit\n");
    printf("--------------------\n");
    
    while (celsius <= upper) {
        fahr = celsius * 1.8 + 32;
        printf("%7.0f | %10.1f\n", celsius, fahr);
        celsius = celsius + step;
    }
}
