package Practice.P1;

@FunctionalInterface
interface P {
    void m();
}

public class K {

    public static void main(String[] args) {
        P p = () -> System.out.println("Yenna Valkai Da");

        p.m();
    }
}


interface Cointainer<T> {
    void set(T a);
    T get();
}