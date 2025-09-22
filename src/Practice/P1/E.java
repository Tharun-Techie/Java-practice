package Practice.P1;
import java.util.ArrayList;

public class E {
    public static void main(String[] args) {

        java.util.ArrayList<Integer> arr = new ArrayList<>();
        int j = 2;

        while (j <= 10_00_000) {
            boolean isPrime = true;

            int n = j;

            for (int i = 2; i <= Math.sqrt(n); i++) {
                if (n % i == 0) {
                    isPrime = false;
                    break;
                }
            }

            if (isPrime) arr.add(n);
            j++;
        }

        System.out.println(arr);

    }
}
