package Practice.P4;

class B {

    B(){
        System.out.println("Parent constructor");
    }
}


class C extends B{
    C(){
        System.out.println("Child Constructor");
    }
}

class Test{

    public static void main(String[] args) {
        C c = new C();
    }
}