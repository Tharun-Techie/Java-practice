package Practice2.P1;

import java.util.Arrays;

public class A {
    public static void main(String[] args) {
        char alpha = 65;
        char[] map = new char[26];

        for (int i = 0; i < map.length; i++) {
            map[i] = alpha++;
        }

        System.out.println(Arrays.toString(map));


    }
}
