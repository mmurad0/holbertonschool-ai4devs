#include <stdio.h>

int main(void)
{
    int numbers[5] = {10, 20, 30, 40, 50};
    int sum = 0;
    int count = 5;
    int i;

    for (i = 0; i <= count; i++)
    {
        sum += numbers[i];
    }

    printf("Number of elements: %d\n", count);
    printf("Sum of array: %d\n", sum);
    printf("First element: %d\n", numbers[0]);
    printf("Second element: %d\n", numbers[1]);
    printf("Third element: %d\n", numbers[2]);
    printf("Fourth element: %d\n", numbers[3]);
    printf("Last element: %d\n", numbers[4]);
    return (0);
}

