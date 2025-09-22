package Practice.P2;

public class A {
    public static void main(String[] args) {
        for (Object key : System.getProperties().keySet()) {
            Object value = System.getProperty((String) key);
            System.out.println(key + " = " + value);
        }
    }
}
