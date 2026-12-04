#include <stdio.h>

int main() {
    int c;

    while ((c = getchar()) != EOF) {
        if (c == '\t') 
            printf("    ");
        else
            printf("%c",c);
    }
}
