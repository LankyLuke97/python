#include <stdio.h>

#define MAXLINE 1000

void copy(char from[], char to[]);
int getline_(char s[], int maxline);

int main() {
    int len, max;
    char line[MAXLINE], longest[MAXLINE];
    max = 0;
    
    while ((len = getline_(line, MAXLINE)) > 0) {
        if (len > max) {
            max = len;
            copy(line, longest);
        }
    }
    if (max > 0) 
        printf("Longest line (length %d): %s\n", max, longest);
    return 0;
}

void copy(char from[], char to[]) {
    int i;
    i = 0;

    while ((to[i] = from[i]) != '\0')
        ++i;
}

int getline_(char s[], int limit) {
    int c, i;
    for (i = 0; i < limit - 1 && (c = getchar()) != EOF && c != '\n'; ++i)
        s[i] = c;
    if (c == '\n') {
        s[i] == c;
        ++i;
    }
    s[i] = '\0';
    return i;
}
