#include <stdio.h>

/**
 * sum_array - adds up every element of an integer array
 * @numbers: the array of integers
 *
 * Return: the sum of all the elements
 */
int sum_array(int numbers[])
{
	int i, total = 0;
	int length = sizeof(numbers) / sizeof(numbers[0]);

	for (i = 0; i < length; i++)
		total += numbers[i];

	return (total);
}

int main(void)
{
	int data[] = {10, 20, 30, 40, 50};

	printf("Sum: %d\n", sum_array(data));
	printf("Expected: 150\n");
	return (0);
}
