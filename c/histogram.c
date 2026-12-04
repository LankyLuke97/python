#include <stdio.h>

#define HISTOGRAM_SLOTS 10
#define IN              1
#define OUT             0
#define MAX_HEIGHT      15

int main() {
    float histogram[HISTOGRAM_SLOTS];
    int c, nc, i, state, normalise;

    for (i = 0; i < HISTOGRAM_SLOTS; ++i) {
        histogram[i] = 0;
    }

    c = nc = state = normalise = 0;

    while ((c = getchar()) != EOF) {
        if (c == ' ' || c == '\t' || c == '\n') {
            if (state == IN) {
                state = OUT;
            }
            if (nc > HISTOGRAM_SLOTS) {
                nc = HISTOGRAM_SLOTS;
            }
            ++histogram[nc-1];
            nc = 0;
        } else {
            ++nc;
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
        printf(" %d", i+1);
    }
    printf("\n");
}
