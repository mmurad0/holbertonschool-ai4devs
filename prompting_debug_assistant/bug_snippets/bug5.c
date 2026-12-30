#include <stdio.h>
double compute_average(const int *scores) {
    int count = sizeof(scores) / sizeof(scores[0]);
    int total = 0;
    int i;
    if (count <= 0) {
        return 0.0;
    }
    for (i = 0; i < count; i++) {
        total += scores[i];
    }
    return total / count;
}
int main(void) {
    int scores[5] = {80, 91, 75, 88, 94};
    double avg = compute_average(scores);
    printf("Expected average: 85.60\n");
    printf("Computed average: %.2f\n", avg);
    return 0;
}
