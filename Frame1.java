import java.awt.*;
public class Frame1  {
    public static void main(String args[]) {
        Frame f = new Frame("Button Example");
        Button b = new Button("Click Here");
        b.setBounds(50, 100, 200, 30);
        f.add(b);
        TextField t1, t2;
        t1 = new TextField("textfield");
        t1.setBounds(50, 100, 200, 30);
        t2 = new TextField("textfield");
        t2.setBounds(50, 150, 200, 30);
        f.add(t1);
        f.add(t2);
        f.setSize(400, 400);
        f.setLayout(null);
        f.setVisible(true);
    }
}