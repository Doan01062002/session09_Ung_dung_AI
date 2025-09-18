// Đoạn code Java hoàn chỉnh sau khi thêm chức năng mới
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;

/**
 * A comprehensive student management system that maintains a list of student names.
 * This class provides functionality to add, find, remove, and manage students.
 * 
 * @author AI Assistant
 * @version 3.0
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
        String trimmedName = name.trim();
        
        // Prevent duplicate names
        if (!findStudent(trimmedName)) {
            studentNames.add(trimmedName);
        }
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
     * Removes a student from the management system.
     * 
     * @param name the name of the student to remove
     * @return true if the student was found and removed, false if student was not found
     * @throws IllegalArgumentException if name is null or empty
     */
    public boolean removeStudent(String name) {
        validateStudentName(name);
        String trimmedName = name.trim();
        
        // Using removeIf with streams for modern approach
        return studentNames.removeIf(studentName -> studentName.equals(trimmedName));
        
        /* Alternative implementation using traditional approach:
        boolean found = false;
        Iterator<String> iterator = studentNames.iterator();
        while (iterator.hasNext()) {
            if (iterator.next().equals(trimmedName)) {
                iterator.remove();
                found = true;
                break; // Remove only first occurrence
            }
        }
        return found;
        */
    }

    /**
     * Removes multiple students from the management system.
     * 
     * @param namesToRemove the list of student names to remove
     * @return the number of students actually removed
     * @throws IllegalArgumentException if namesToRemove is null
     */
    public int removeStudents(List<String> namesToRemove) {
        if (Objects.isNull(namesToRemove)) {
            throw new IllegalArgumentException("Names list cannot be null");
        }
        
        List<String> validNames = namesToRemove.stream()
                .filter(Objects::nonNull)
                .map(String::trim)
                .filter(name -> !name.isEmpty())
                .collect(Collectors.toList());
        
        int removedCount = 0;
        for (String name : validNames) {
            if (removeStudent(name)) {
                removedCount++;
            }
        }
        
        return removedCount;
    }

    /**
     * Removes all students from the management system.
     * 
     * @return the number of students that were removed
     */
    public int removeAllStudents() {
        int count = studentNames.size();
        studentNames.clear();
        return count;
    }

    /**
     * Checks if the student management system is empty.
     * 
     * @return true if no students are registered, false otherwise
     */
    public boolean isEmpty() {
        return studentNames.isEmpty();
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
     * Finds all students whose names contain the specified substring (case-insensitive).
     * 
     * @param searchTerm the term to search for
     * @return a list of student names containing the search term
     * @throws IllegalArgumentException if searchTerm is null or empty
     */
    public List<String> findStudentsContaining(String searchTerm) {
        validateStudentName(searchTerm);
        String lowerSearchTerm = searchTerm.trim().toLowerCase();
        
        return studentNames.stream()
                .filter(name -> name.toLowerCase().contains(lowerSearchTerm))
                .collect(Collectors.toList());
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

    /**
     * Returns a string representation of the StudentManager.
     * 
     * @return a string containing all student names
     */
    @Override
    public String toString() {
        if (isEmpty()) {
            return "StudentManager: No students registered";
        }
        return "StudentManager: " + studentNames.size() + " students - " + 
               String.join(", ", studentNames);
    }

    /**
     * Checks if this StudentManager is equal to another object.
     * 
     * @param obj the object to compare with
     * @return true if the objects are equal
     */
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        StudentManager that = (StudentManager) obj;
        return Objects.equals(studentNames, that.studentNames);
    }

    /**
     * Returns the hash code for this StudentManager.
     * 
     * @return the hash code
     */
    @Override
    public int hashCode() {
        return Objects.hash(studentNames);
    }
}