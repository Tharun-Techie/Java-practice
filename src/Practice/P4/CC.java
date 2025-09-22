package Practice.P4;

public class CC {

    private CC(){
        System.out.println("Private Constructor is called");
    }

    public static CC getInstance(){
        return new CC();
    }
}


class CCC{
    public static void main(String[] args) {
        CC.getInstance();

    }
}