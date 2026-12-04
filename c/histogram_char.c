#include <stdio.h>

#define HISTOGRAM_SLOTS 26
#define MAX_HEIGHT      15

int main() {
    float histogram[HISTOGRAM_SLOTS];
    int c, i, normalise;

    for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
        histogram[i] = 0;
    }

    c = normalise = 0;

    while ((c = getchar()) != EOF) {
        if (c >= 'A' && c <= 'Z') {
            c = c - 'A' + 'a';
        }

        if (c >= 'a' && c <= 'z') {
            ++histogram[c-'a'];
        }
    }

    for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
        if (histogram[i] > normalise) {
            normalise = histogram[i];
        }
    }

    if (normalise == 0) {
        normalise = 1;
    }

    for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
        histogram[i] = MAX_HEIGHT * histogram[i] / normalise;
    }

    float row;
    for (row = MAX_HEIGHT; row > 0; --row) {
        printf("\t\t");
        for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
            if (row <= histogram[i]) {
                printf(" #");
            } else {
                printf("  ");
            }
        }
        printf("\n");
    }
    printf("Word length:\t");
    for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
        printf(" %c", i+'a');
    }
    printf("\n");
}
