// Đoạn code Java ban đầu
import java.util.ArrayList;

public class StudentManager {
    private ArrayList<String> studentNames;

    public StudentManager() {
        this.studentNames = new ArrayList<>();
    }

    // Thêm sinh viên
    public void addStudent(String name) {
        studentNames.add(name);
    }

    // Tìm sinh viên
    public boolean findStudent(String name) {
        for (int i = 0; i < studentNames.size(); i++) {
            if (studentNames.get(i).equals(name)) {
                return true;
            }
        }
        return false;
    }
}