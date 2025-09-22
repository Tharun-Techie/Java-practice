package Practice.P4;
class Student{

    private String name;
    private int age;
    Student(){

    }

    public String getName(){
        return name;

    }

    public int getAge(){
        return age;
    }
    
    public void setName(String name){
        this.name = name;
    }

    public void setAge(int age){
        this.age = age;
    }

}




class Parent{
    public void m(){
        System.out.println("No-Args Method");
    }

    public void m(int a){
        System.out.println("Int-Arge Mathod");
    }

    public void n(){
        System.out.println("Parent Method");
    }
}

class Child extends Parent{
    @Override
    public void n(){
        System.out.println("Child mathod");
    }
}

class Book{

    private String title;
    private String author;

    Book(String title, String author){
        this.title = title;
        this.author = author;

    }

    Book(){
        
    }

}