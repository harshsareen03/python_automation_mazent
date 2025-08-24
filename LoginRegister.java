import java.util.HashMap;
import java.util.Scanner;

public class LoginRegister {
    private static HashMap<String, String> users = new HashMap<>();

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        while (true) {
            System.out.println("\n1. Register\n2. Login\n3. Exit");
            String choice = sc.nextLine();
            if (choice.equals("1")) {
                System.out.print("Enter username: ");
                String username = sc.nextLine();
                System.out.print("Enter password: ");
                String password = sc.nextLine();
                if (users.containsKey(username)) {
                    System.out.println("Username already exists.");
                } else {
                    users.put(username, password);
                    System.out.println("Registration successful.");
                }
            } else if (choice.equals("2")) {
                System.out.print("Enter username: ");
                String username = sc.nextLine();
                System.out.print("Enter password: ");
                String password = sc.nextLine();
                if (users.containsKey(username) && users.get(username).equals(password)) {
                    System.out.println("Login successful.");
                } else {
                    System.out.println("Invalid username or password.");
                }
            } else if (choice.equals("3")) {
                System.out.println("Exiting...");
                break;
            } else {
                System.out.println("Invalid choice.");
            }
        }
        sc.close();
    }
}
