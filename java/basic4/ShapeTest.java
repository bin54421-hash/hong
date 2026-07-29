public abstract class ShapeTest {
    abstract public void draw();

    public static class Circle extends ShapeTest {
        @Override
        public void draw() {
            System.out.println("Circle draw");
        }
    }

 
    public static class Rect extends ShapeTest {
        @Override
        public void draw() {
            System.out.println("Rect draw");
        }
    }

    public static void main(String[] args) {
        ShapeTest c = new Circle();
        ShapeTest r = new Rect();
        c.draw();
        r.draw();
    }
}
