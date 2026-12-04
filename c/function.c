#include <stdio.h>

int power(int b, int p);

int main() {
    int i;

    for (i = 0; i < 10; ++i)
        printf("%d %d %d\n", i, power(2, i), power(-3, i));

    return 0;
}

int power(int b, int p) {
    int i;

    for (i = 1; p > 0; --p) 
        i *= b;
    return i;
}
