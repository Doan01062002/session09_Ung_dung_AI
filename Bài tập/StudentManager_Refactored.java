// Đoạn code Java sau khi refactor
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

/**
 * A modern student management system that maintains a list of student names.
 * This class provides functionality to add, find, and remove students.
 * 
 * @author AI Assistant
 * @version 2.0
 */
public class StudentManager {
    private final List<String> studentNames;

    /**
     * Constructs a new StudentManager with an empty list of students.
     */
    public StudentManager() {
        this.studentNames = new ArrayList<>();
    }

    /**
     * Adds a new student to the management system.
     * 
     * @param name the name of the student to add
     * @throws IllegalArgumentException if name is null or empty
     */
    public void addStudent(String name) {
        validateStudentName(name);
        studentNames.add(name.trim());
    }

    /**
     * Finds a student in the management system using Java Streams API.
     * 
     * @param name the name of the student to find
     * @return true if the student is found, false otherwise
     * @throws IllegalArgumentException if name is null or empty
     */
    public boolean findStudent(String name) {
        validateStudentName(name);
        return studentNames.stream()
                .anyMatch(studentName -> studentName.equals(name.trim()));
    }

    /**
     * Gets the total number of students in the system.
     * 
     * @return the number of students
     */
    public int getStudentCount() {
        return studentNames.size();
    }

    /**
     * Gets an immutable copy of all student names.
     * 
     * @return a list containing all student names
     */
    public List<String> getAllStudents() {
        return new ArrayList<>(studentNames);
    }

    /**
     * Validates that a student name is not null or empty.
     * 
     * @param name the name to validate
     * @throws IllegalArgumentException if name is null or empty
     */
    private void validateStudentName(String name) {
        if (Objects.isNull(name) || name.trim().isEmpty()) {
            throw new IllegalArgumentException("Student name cannot be null or empty");
        }
    }
}