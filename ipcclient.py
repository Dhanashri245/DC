import java.io.*;
import java.net.*;
import java.util.*;

public class Client {
    public static void main(String[] args) {

        try (Scanner userInput = new Scanner(System.in);
             Socket s = new Socket("localhost", 6666);
             DataOutputStream dout = new DataOutputStream(s.getOutputStream())) {

            System.out.println("Enter 1st number:");
            int a = userInput.nextInt();

            System.out.println("Enter 2nd number:");
            int b = userInput.nextInt();

            dout.writeInt(a);
            dout.writeInt(b);
            dout.flush();

        } catch (Exception e) {
            System.out.println(e);
        }
    }
}