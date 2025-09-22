package Practice.P1;

public class J<T> {

    J(T value){
        p(value);
    }

    void p(T value) {
        System.out.println("Generic Types: "+value);
    }

    public static void main(String[] args) {
        J j = new J(true);




    }
}
