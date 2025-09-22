package Practice.P1;

// Java implementation of the approach

class GFGG {

    // Function to print the required pattern
    public static void pattern(int n) {

        // Calculating boundary size
        int size = 2 * n - 1;

        for (int i = 1; i <= size; i++) {
            for (int j = 1; j <= size; j++) {

                // Printing the values
                System.out.print(Math.max(
                        Math.abs(i - n),
                        Math.abs(j - n)) + 1 + " ");
            }
            System.out.println();
        }
    }

    // Driver code
    public static void main(String[] args) {
        int n = 5;

        pattern(n);
    }
}

// This code is contributed by Yuvaraj R