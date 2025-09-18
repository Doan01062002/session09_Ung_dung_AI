// Test class để demo các chức năng của StudentManager
public class StudentManagerTest {
    public static void main(String[] args) {
        System.out.println("=== TESTING STUDENT MANAGER ===\n");
        
        StudentManager manager = new StudentManager();
        
        // Test 1: Add students
        System.out.println("1. Testing addStudent():");
        manager.addStudent("Nguyen Van A");
        manager.addStudent("Tran Thi B");
        manager.addStudent("Le Van C");
        manager.addStudent("Pham Thi D");
        System.out.println("Added 4 students");
        System.out.println("Total students: " + manager.getStudentCount());
        System.out.println("All students: " + manager.getAllStudents());
        System.out.println();
        
        // Test 2: Find students
        System.out.println("2. Testing findStudent():");
        System.out.println("Find 'Nguyen Van A': " + manager.findStudent("Nguyen Van A"));
        System.out.println("Find 'Not Exist': " + manager.findStudent("Not Exist"));
        System.out.println();
        
        // Test 3: Remove single student
        System.out.println("3. Testing removeStudent():");
        System.out.println("Remove 'Tran Thi B': " + manager.removeStudent("Tran Thi B"));
        System.out.println("Remove 'Not Exist': " + manager.removeStudent("Not Exist"));
        System.out.println("Remaining students: " + manager.getAllStudents());
        System.out.println();
        
        // Test 4: Search functionality
        System.out.println("4. Testing findStudentsContaining():");
        manager.addStudent("Nguyen Van X");
        manager.addStudent("Nguyen Thi Y");
        System.out.println("Students containing 'Nguyen': " + manager.findStudentsContaining("Nguyen"));
        System.out.println("Students containing 'Van': " + manager.findStudentsContaining("Van"));
        System.out.println();
        
        // Test 5: Multiple operations
        System.out.println("5. Testing multiple operations:");
        System.out.println("Is empty: " + manager.isEmpty());
        System.out.println("Student count: " + manager.getStudentCount());
        System.out.println("Manager toString(): " + manager.toString());
        System.out.println();
        
        // Test 6: Remove all
        System.out.println("6. Testing removeAllStudents():");
        int removedCount = manager.removeAllStudents();
        System.out.println("Removed " + removedCount + " students");
        System.out.println("Is empty now: " + manager.isEmpty());
        System.out.println("Manager toString(): " + manager.toString());
        System.out.println();
        
        // Test 7: Error handling
        System.out.println("7. Testing error handling:");
        try {
            manager.addStudent(null);
        } catch (IllegalArgumentException e) {
            System.out.println("Caught expected error for null name: " + e.getMessage());
        }
        
        try {
            manager.addStudent("   ");
        } catch (IllegalArgumentException e) {
            System.out.println("Caught expected error for empty name: " + e.getMessage());
        }
        
        System.out.println("\n=== ALL TESTS COMPLETED ===");
    }
}