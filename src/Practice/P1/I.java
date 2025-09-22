package Practice.P1;

public class I {

    public static void main(String[] args) {

        // switch -> byte, short,int,char,string(1.7)
        // case always be leterals 10 ,'x' ,"java"
        // switch ("hello") {
        // case "h0llo":
        // System.out.println("Case matched");
        // break;
        // default :
        // System.out.println("Nothing Matched");
        // }

        int n = 5;
        int a = 1;
        for (int i = n; i >= 0; i--) {
            for (int k = 0; k < n - i; k++) {
                System.out.print("  ");
            }

            for (int j = 0; j < 2 * i + 1; j++) {
                System.out.print(" " + a++);
            }
            System.out.println();
        }

    }
}
