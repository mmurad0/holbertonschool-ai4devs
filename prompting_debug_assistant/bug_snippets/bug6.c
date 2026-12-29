#include <stdio.h>

int main(void) {
    int numbers[5] = {10, 20, 30, 40, 50};
    int sum = 0;

    for (int i = 0; i <= 5; i++) {
        sum += numbers[i];
    }

    printf("Sum of array: %d\n", sum);
    printf("First element: %d\n", numbers[0]);
    printf("Last element: %d\n", numbers[4]);
    return 0;
}
