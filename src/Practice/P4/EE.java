package Practice.P4;

public class EE {

    void m1(int a, long b) {
        System.out.println("int a, long b");
    }

    void m1(long a, int b) {
        System.out.println("long a, int b");
    }

    public static void main(String[] args) {
        EE e = new EE();

       // functional ambiguous e.m1(10,10);
    }
}
