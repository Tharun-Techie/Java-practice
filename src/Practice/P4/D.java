package Practice.P4;

public class D {

    D(String s){
        System.out.println("Parent");
    }

        D(int a){
        this("APPLE");
        System.out.println("Parent -int - args");
    }
}

class DD extends D{
  DD(){
       super(10);
  }
    public static void main(String[] args) {
       DD dd = new DD();
    }
}

