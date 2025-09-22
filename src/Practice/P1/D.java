package Practice.P1;

public class D {
    public static void main(String[] args) {
        int n = 100;

// 1st option
        String s1 = String.valueOf(n);

        System.out.println(s1.getClass().getName());


        // 2nd option

        String s2 = Integer.toString(n);

        System.out.println(s2.getClass().getName());

        // 3rd option

        String s3 = ""+n;

        System.out.println(s3.getClass().getName());

        // 4th option

        StringBuilder s4 = new StringBuilder();

        s4.append(n);

        System.out.println(s4.getClass().getName());

        // 5th option

        String s5 = String.format("%d",n);

        System.out.println(s5.getClass().getName());

    }
}
