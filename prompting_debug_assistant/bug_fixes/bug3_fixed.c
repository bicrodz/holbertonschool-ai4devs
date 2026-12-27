#include <stdio.h>
#include <assert.h>

/**
 * sum_array - adds up every element of an integer array
 * @numbers: the array of integers
 * @length: the number of elements in the array
 *
 * Return: the sum of all the elements
 */
int sum_array(int numbers[], int length)
{
	int i, total = 0;

	for (i = 0; i < length; i++)
		total += numbers[i];

	return (total);
}

int main(void)
{
	int data[] = {10, 20, 30, 40, 50};
	int single[] = {7};
	int mixed[] = {-5, 5, 10};

	printf("Sum: %d\n", sum_array(data, sizeof(data) / sizeof(data[0])));
	printf("Expected: 150\n");

	assert(sum_array(data, sizeof(data) / sizeof(data[0])) == 150);
	assert(sum_array(single, 1) == 7);
	assert(sum_array(mixed, 3) == 10);
	assert(sum_array(data, 0) == 0);
	printf("All tests passed\n");
	return (0);
}
