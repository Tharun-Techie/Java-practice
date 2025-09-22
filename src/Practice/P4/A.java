package Practice.P4;

import Practice.P3.C;


public class A {

    public static void main(String[] args) {
        System.out.println("Hello Java!!");

        C c = new C();
        c.m();


    }
}


interface P {

    void m1();

    void m2();

}

abstract class Q implements P{
    @Override
    public void m1(){
        System.out.println("s");
    }

}

