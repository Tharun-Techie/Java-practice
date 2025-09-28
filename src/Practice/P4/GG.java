package Practice.P4;

import java.io.IOException;

public class GG {

    int GG() {
        System.out.println("aaa");
        return 10;
    }

    public static void main(String[] args) {

        try {
            m();
        } catch (Exception e) {
            System.out.println(e);
        }
    }


    static void m() throws Exception {
        throw new IOException("Exception Occurred");
    }
}


