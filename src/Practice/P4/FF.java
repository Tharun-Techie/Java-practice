package Practice.P4;

import java.util.ArrayList;
import java.util.List;

interface Shape {

    double calculateArea();

    double calculatePerimeter();


}

class Circle implements Shape {

    private double radius;

    Circle(double radius) {
        this.radius = radius;
    }

    public double calculateArea() {

        return 2 * 3.142 * Math.pow(radius, 2);
    }

    public double calculatePerimeter() {
        return 2 * 3.142 * radius;
    }
}

class Rectangle implements Shape {
    private double length, bredth;

    Rectangle(double l, double b) {
        this.length = l;
        this.bredth = b;
    }

    @Override
    public double calculateArea() {
        return length * bredth;
    }

    @Override
    public double calculatePerimeter() {
        return 2 * (length + bredth);

    }
}


public class FF {
    public static void main(String[] args) {
        Circle c = new Circle(10);

        System.out.println(c.calculateArea());

        Rectangle r = new Rectangle(10, 20);

        System.out.println(r.calculatePerimeter());
    }

    List<Integer> li = new ArrayList<Integer>();
}