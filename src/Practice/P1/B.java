package Practice.P1;

public class B {
    final static int x;

    static {
        x = 10;
    }

    public static void main(String[] args) {
        System.out.println(B.x);
    }
}
