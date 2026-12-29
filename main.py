import tkinter as tk
from tkinter import ttk, messagebox

class Person:
    def __init__(self, age: int):
        self.age = age

    def get_age(self) -> int:
        return self.age

class Student(Person):
    def __init__(self, student_id: str, age: int, gpa: float = 0.0):
        super().__init__(age)
        self.id = student_id
        self._gpa = gpa
        self.professors: list["Professor"] = []

    def get_gpa(self) -> float:
        return self._gpa

    def add_professor(self, professor: "Professor") -> None:
        if professor not in self.professors:
            self.professors.append(professor)
            professor.add_student(self)

    def __str__(self) -> str:
        return f"Student(id={self.id}, age={self.get_age()}, gpa={self.get_gpa():.2f})"

class Professor(Person):
    def __init__(self, title: str, age: int):
        super().__init__(age)
        self.title = title
        self.students: list[Student] = []

    def teach(self) -> str:
        # Diyagramda None döner; GUI'de göstermek için konsola yazıp metin döndürüyoruz.
        student_ids = ", ".join(s.id for s in self.students) or "no students yet"
        msg = f"{self.title} is teaching ({student_ids})."
        print(msg)
        return msg

    def add_student(self, student: Student) -> None:
        if student not in self.students:
            self.students.append(student)
            student.add_professor(self)

    def __str__(self) -> str:
        return f"Professor(title={self.title}, age={self.get_age()})"

class UniversityApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Student - Professor Class Diagram GUI")
        self.root.geometry("760x540")
        self.root.minsize(680, 480)

        self.students: list[Student] = []
        self.professors: list[Professor] = []

        self._build_ui()
        self._seed_sample_data()

    def _build_ui(self):
        # Üst bölüm: Öğrenci ve Profesör ekleme formları
        top_frame = ttk.Frame(self.root, padding=10)
        top_frame.pack(fill=tk.X)

        # Student Form
        student_frame = ttk.LabelFrame(top_frame, text="Add Student (inherits Person)", padding=10)
        student_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        ttk.Label(student_frame, text="ID:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.stu_id_entry = ttk.Entry(student_frame, width=18)
        self.stu_id_entry.grid(row=0, column=1, pady=2, padx=5)

        ttk.Label(student_frame, text="Age:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.stu_age_entry = ttk.Entry(student_frame, width=18)
        self.stu_age_entry.grid(row=1, column=1, pady=2, padx=5)

        ttk.Label(student_frame, text="GPA:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.stu_gpa_entry = ttk.Entry(student_frame, width=18)
        self.stu_gpa_entry.grid(row=2, column=1, pady=2, padx=5)

        ttk.Button(student_frame, text="Add Student", command=self.add_student).grid(
            row=3, column=0, columnspan=2, pady=(8, 0), sticky=tk.EW
        )

        # Professor Form
        prof_frame = ttk.LabelFrame(top_frame, text="Add Professor (inherits Person)", padding=10)
        prof_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        ttk.Label(prof_frame, text="Title:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.prof_title_entry = ttk.Entry(prof_frame, width=18)
        self.prof_title_entry.grid(row=0, column=1, pady=2, padx=5)

        ttk.Label(prof_frame, text="Age:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.prof_age_entry = ttk.Entry(prof_frame, width=18)
        self.prof_age_entry.grid(row=1, column=1, pady=2, padx=5)

        ttk.Button(prof_frame, text="Add Professor", command=self.add_professor).grid(
            row=3, column=0, columnspan=2, pady=(32, 0), sticky=tk.EW
        )

        # Orta bölüm: Listeler
        mid_frame = ttk.Frame(self.root, padding=(10, 0, 10, 10))
        mid_frame.pack(fill=tk.BOTH, expand=True)

        # Students List
        stu_list_frame = ttk.LabelFrame(mid_frame, text="Students", padding=8)
        stu_list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

        self.stu_listbox = tk.Listbox(stu_list_frame, exportselection=False)
        self.stu_listbox.pack(fill=tk.BOTH, expand=True)

        # Professors List
        prof_list_frame = ttk.LabelFrame(mid_frame, text="Professors", padding=8)
        prof_list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))

        self.prof_listbox = tk.Listbox(prof_list_frame, exportselection=False)
        self.prof_listbox.pack(fill=tk.BOTH, expand=True)

        # Aksiyon Butonları (İlişki kurma ve metot çağırma)
        action_frame = ttk.Frame(self.root, padding=(10, 0, 10, 10))
        action_frame.pack(fill=tk.X)

        ttk.Button(
            action_frame,
            text="Link Selected Student <-> Professor",
            command=self.link_selected,
        ).pack(side=tk.LEFT, padx=(0, 5))

        ttk.Button(
            action_frame,
            text="Student.get_gpa() / get_age()",
            command=self.show_student_info,
        ).pack(side=tk.LEFT, padx=5)

        ttk.Button(
            action_frame,
            text="Professor.teach()",
            command=self.call_teach,
        ).pack(side=tk.LEFT, padx=5)

        # Alt bölüm: Çıktı / Log alanı
        log_frame = ttk.LabelFrame(self.root, text="Output", padding=8)
        log_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.output_label = ttk.Label(log_frame, text="Ready.", anchor=tk.W)
        self.output_label.pack(fill=tk.X)

    def _seed_sample_data(self):
        s1 = Student("S1001", 20, 3.45)
        s2 = Student("S1002", 22, 3.80)
        p1 = Professor("Dr. Smith", 45)
        p1.add_student(s1)

        self.students.extend([s1, s2])
        self.professors.append(p1)
        self._refresh_lists()

    def _refresh_lists(self):
        self.stu_listbox.delete(0, tk.END)
        for s in self.students:
            profs = ", ".join(p.title for p in s.professors) or "None"
            self.stu_listbox.insert(
                tk.END, f"{s.id} | Age: {s.get_age()} | GPA: {s.get_gpa():.2f} | Profs: [{profs}]"
            )

        self.prof_listbox.delete(0, tk.END)
        for p in self.professors:
            stus = ", ".join(s.id for s in p.students) or "None"
            self.prof_listbox.insert(
                tk.END, f"{p.title} | Age: {p.get_age()} | Students: [{stus}]"
            )

    def _log(self, message: str):
        self.output_label.config(text=message)

    def add_student(self):
        sid = self.stu_id_entry.get().strip()
        age_str = self.stu_age_entry.get().strip()
        gpa_str = self.stu_gpa_entry.get().strip() or "0.0"

        if not sid or not age_str:
            messagebox.showwarning("Input Error", "Student ID and Age are required.")
            return

        try:
            age = int(age_str)
            gpa = float(gpa_str)
        except ValueError:
            messagebox.showerror("Input Error", "Age must be an integer and GPA must be a number.")
            return

        student = Student(sid, age, gpa)
        self.students.append(student)
        self._refresh_lists()
        self.stu_id_entry.delete(0, tk.END)
        self.stu_age_entry.delete(0, tk.END)
        self.stu_gpa_entry.delete(0, tk.END)
        self._log(f"Added {student}")

    def add_professor(self):
        title = self.prof_title_entry.get().strip()
        age_str = self.prof_age_entry.get().strip()

        if not title or not age_str:
            messagebox.showwarning("Input Error", "Professor Title and Age are required.")
            return

        try:
            age = int(age_str)
        except ValueError:
            messagebox.showerror("Input Error", "Age must be an integer.")
            return

        professor = Professor(title, age)
        self.professors.append(professor)
        self._refresh_lists()
        self.prof_title_entry.delete(0, tk.END)
        self.prof_age_entry.delete(0, tk.END)
        self._log(f"Added {professor}")

    def _get_selected_student(self) -> Student | None:
        sel = self.stu_listbox.curselection()
        if not sel:
            messagebox.showinfo("Selection", "Please select a Student from the list.")
            return None
        return self.students[sel[0]]

    def _get_selected_professor(self) -> Professor | None:
        sel = self.prof_listbox.curselection()
        if not sel:
            messagebox.showinfo("Selection", "Please select a Professor from the list.")
            return None
        return self.professors[sel[0]]

    def link_selected(self):
        student = self._get_selected_student()
        professor = self._get_selected_professor()
        if not student or not professor:
            return

        student.add_professor(professor)
        self._refresh_lists()
        self._log(f"Linked {student.id} <--> {professor.title}")

    def show_student_info(self):
        student = self._get_selected_student()
        if not student:
            return
        self._log(f"{student.id}: get_age() -> {student.get_age()}, get_gpa() -> {student.get_gpa():.2f}")

    def call_teach(self):
        professor = self._get_selected_professor()
        if not professor:
            return
        self._log(professor.teach())

if __name__ == "__main__":
    root = tk.Tk()
    app = UniversityApp(root)
    root.mainloop()
