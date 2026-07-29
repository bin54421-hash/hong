

package basic3;

class Person3 {
    public String name;
    public Person3(String name){
        this.name = name;
    }
}

class Student3 extends Person3{
    public Student3(String nmae){
        super(nmae);
    }
}

public class Updown3 {
    public static void main(String[] args) {
        Person3 person = new Student3("홍길동");
        System.out.println(person.name);
    }
}
