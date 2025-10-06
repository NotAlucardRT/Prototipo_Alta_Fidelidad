"""
Prototipo de alta fidelidad:
GUI con Tkinter con pantallas principales del sistema academico.
Guarda datos en db_gui.json en la misma carpeta.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path

DB_FILE = Path("db_gui.json")

DEFAULT_DB = {
    "students": {},
    "grades": {},
    "attendance": {}
}

def load_db():
    if DB_FILE.exists():
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_DB.copy()  # Return a copy to avoid modifying the default

def save_db(db):
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Academico - Prototipo (Alta Fidelidad)")
        self.geometry("900x600")
        self.minsize(700,500)
        self.db = load_db()  # Now properly initializes if no file exists
        self.style = ttk.Style(self)
        self._create_widgets()

    def _create_widgets(self):
        nav = ttk.Frame(self, padding=10)
        nav.pack(fill='x')
        ttk.Label(nav, text="Sistema Academico", font=("Times New Roman", 16)).pack(side='left')
        btn_frame = ttk.Frame(nav)
        btn_frame.pack(side='right')
        ttk.Button(btn_frame, text="Matricula", command=self.show_matricula).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Calificaciones", command=self.show_calificaciones).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Asistencia", command=self.show_asistencia).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Boletin", command=self.show_boletin).pack(side='left', padx=5)

        self.container = ttk.Frame(self, padding=10)
        self.container.pack(fill='both', expand=True)

        self.frames = {}
        for F in (HomeFrame, MatriculaFrame, CalificacionesFrame, AsistenciaFrame, BoletinFrame):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky='nsew')

        self.show_frame("HomeFrame")  # Fixed: Use string name instead of class

    def show_frame(self, name):
        frame = self.frames[name]
        frame.tkraise()

    def show_matricula(self):
        self.show_frame("MatriculaFrame")

    def show_calificaciones(self):
        self.show_frame("CalificacionesFrame")

    def show_asistencia(self):
        self.show_frame("AsistenciaFrame")

    def show_boletin(self):
        self.show_frame("BoletinFrame")

class HomeFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        ttk.Label(self, text="Bienvenido al Sistema Academico", font=("Times New Roman", 14)).pack(pady=20)
        ttk.Label(self, text="Utilice los botones en la parte superior para navegar a través de la aplicacion", font=("Times New Roman", 12)).pack(pady=10)

class MatriculaFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        ttk.Label(self, text="Registrar Matrícula", font=("Segoe UI", 12)).grid(row=0, column=0, sticky='w', pady=5)
        form = ttk.Frame(self, padding=10)
        form.grid(row=1, column=0, sticky='nw')

        ttk.Label(form, text="ID:").grid(row=0, column=0, sticky='e')
        self.entry_id = ttk.Entry(form, width=30); self.entry_id.grid(row=0, column=1, pady=2)
        ttk.Label(form, text="Nombre completo:").grid(row=1, column=0, sticky='e')
        self.entry_name = ttk.Entry(form, width=50); self.entry_name.grid(row=1, column=1, pady=2)
        ttk.Label(form, text="Grado:").grid(row=2, column=0, sticky='e')
        self.entry_grade = ttk.Entry(form, width=20); self.entry_grade.grid(row=2, column=1, pady=2, sticky='w')

        ttk.Button(form, text="Registrar", command=self.register).grid(row=3, column=1, pady=10, sticky='w')
        ttk.Label(self, text="Estudiantes registrados:", font=("Segoe UI", 11)).grid(row=4, column=0, sticky='w')
        self.tree = ttk.Treeview(self, columns=('ID','Nombre','Grado'), show='headings', height=8)
        for c in ('ID','Nombre','Grado'):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=200)
        self.tree.grid(row=5, column=0, sticky='nsew', pady=5)
        self.load_students()

    def register(self):
        sid = self.entry_id.get().strip()
        name = self.entry_name.get().strip()
        grade = self.entry_grade.get().strip()
        if not sid or not name or not grade:
            messagebox.showwarning("Validación", "Complete todos los campos.")
            return
        if sid in self.controller.db['students']:
            messagebox.showwarning("Validación", "ID de estudiante ya existe.")
            return
        self.controller.db['students'][sid] = {"name": name, "grade": grade}
        save_db(self.controller.db)
        messagebox.showinfo("Registro", f"Estudiante {name} registrado.")
        self.entry_id.delete(0,'end'); self.entry_name.delete(0,'end'); self.entry_grade.delete(0,'end')
        self.load_students()

    def load_students(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for sid, info in self.controller.db.get('students',{}).items():
            self.tree.insert('', 'end', values=(sid, info.get('name'), info.get('grade')))

class CalificacionesFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        ttk.Label(self, text="Registro de Calificaciones", font=("Segoe UI", 12)).grid(row=0, column=0, sticky='w', pady=5)

        # Formulario de registro de notas
        form = ttk.Frame(self, padding=10)
        form.grid(row=1, column=0, sticky='nw')
        ttk.Label(form, text="ID estudiante:").grid(row=0, column=0, sticky='e')
        self.entry_id = ttk.Entry(form, width=20)
        self.entry_id.grid(row=0, column=1, pady=2)

        ttk.Label(form, text="Materia:").grid(row=1, column=0, sticky='e')
        self.entry_subj = ttk.Entry(form, width=30)
        self.entry_subj.grid(row=1, column=1, pady=2)

        ttk.Label(form, text="Nota (0-5):").grid(row=2, column=0, sticky='e')
        self.entry_grade = ttk.Entry(form, width=10)
        self.entry_grade.grid(row=2, column=1, pady=2, sticky='w')

        ttk.Button(form, text="Registrar Nota", command=self.register_grade).grid(row=3, column=1, pady=10, sticky='w')

        ttk.Label(self, text="Consultar calificaciones por estudiante:", font=("Segoe UI", 11)).grid(row=4, column=0, sticky='w', pady=5)

        # Consulta de notas
        consult_frame = ttk.Frame(self, padding=5)
        consult_frame.grid(row=5, column=0, sticky='nw')
        ttk.Label(consult_frame, text="ID estudiante:").grid(row=0, column=0, sticky='e')
        self.consult_id = ttk.Entry(consult_frame, width=20)
        self.consult_id.grid(row=0, column=1, padx=5)
        ttk.Button(consult_frame, text="Consultar", command=self.show_grades).grid(row=0, column=2, padx=5)

        self.tree = ttk.Treeview(self, columns=('Materia', 'Nota'), show='headings', height=8)
        self.tree.heading('Materia', text='Materia')
        self.tree.heading('Nota', text='Nota')
        self.tree.column('Materia', width=200)
        self.tree.column('Nota', width=100)
        self.tree.grid(row=6, column=0, sticky='nsew', pady=5)

    def register_grade(self):
        sid = self.entry_id.get().strip()
        subj = self.entry_subj.get().strip()
        try:
            val = float(self.entry_grade.get().strip())
            if not 0 <= val <= 5:
                raise ValueError
        except:
            messagebox.showwarning("Validación", "Nota debe ser un número entre 0 y 5.")
            return
        if sid not in self.controller.db.get('students', {}):
            messagebox.showwarning("Validación", "Estudiante no registrado.")
            return
        if subj in self.controller.db.setdefault('grades', {}).setdefault(sid, {}):
            if not messagebox.askyesno("Confirmar", "La materia ya tiene una nota. ¿Sobrescribir?"):
                return
        self.controller.db.setdefault('grades', {}).setdefault(sid, {})[subj] = val
        save_db(self.controller.db)
        messagebox.showinfo("Registro", "Nota registrada correctamente.")
        self.entry_id.delete(0, 'end')  # Clear ID as well for better UX
        self.entry_subj.delete(0, 'end')
        self.entry_grade.delete(0, 'end')

    def show_grades(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        sid = self.consult_id.get().strip()
        if not sid:
            messagebox.showwarning("Validación", "Ingrese un ID de estudiante.")
            return
        if sid not in self.controller.db.get('students', {}):
            messagebox.showwarning("Validación", "Estudiante no registrado.")
            return
        grades = self.controller.db.get('grades', {}).get(sid, {})
        if not grades:
            messagebox.showinfo("Consulta", "No hay calificaciones para este estudiante.")
            return
        for subj, note in grades.items():
            self.tree.insert('', 'end', values=(subj, f"{note:.2f}"))

class AsistenciaFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        ttk.Label(self, text="Registro de Asistencia", font=("Segoe UI", 12)).pack(anchor='w', pady=5)

        form = ttk.Frame(self, padding=10)
        form.pack(anchor='nw')

        ttk.Label(form, text="ID estudiante:").grid(row=0, column=0, sticky='e')
        self.entry_id = ttk.Entry(form, width=20)
        self.entry_id.grid(row=0, column=1, pady=2)

        ttk.Label(form, text="Fecha (YYYY-MM-DD):").grid(row=1, column=0, sticky='e')
        self.entry_date = ttk.Entry(form, width=20)
        self.entry_date.grid(row=1, column=1, pady=2)

        ttk.Label(form, text="Estado (P/A/T):").grid(row=2, column=0, sticky='e')
        self.entry_status = ttk.Entry(form, width=10)
        self.entry_status.grid(row=2, column=1, pady=2, sticky='w')

        ttk.Button(form, text="Registrar Asistencia", command=self.register_attendance).grid(row=3, column=1, pady=10, sticky='w')

        # Add a simple list view for registered attendances
        ttk.Label(self, text="Asistencias registradas (últimas 10):", font=("Segoe UI", 11)).pack(anchor='w', pady=(20,5))
        self.tree = ttk.Treeview(self, columns=('Fecha', 'Estado'), show='headings', height=10)
        self.tree.heading('Fecha', text='Fecha')
        self.tree.heading('Estado', text='Estado')
        self.tree.column('Fecha', width=150)
        self.tree.column('Estado', width=100)
        self.tree.pack(fill='both', expand=True, padx=10, pady=5)
        self.load_attendances()

    def register_attendance(self):
        sid = self.entry_id.get().strip()
        date = self.entry_date.get().strip()
        status = self.entry_status.get().strip().upper()

        if not sid or not date or not status:
            messagebox.showwarning("Validación", "Complete todos los campos.")
            return
        if sid not in self.controller.db.get('students', {}):
            messagebox.showwarning("Validación", "Estudiante no registrado.")
            return
        # Check if date already exists for this student
        if date in self.controller.db.setdefault('attendance', {}).setdefault(sid, {}):
            if not messagebox.askyesno("Confirmar", "¿Sobrescribir el registro de asistencia para esta fecha?"):
                return
        self.controller.db.setdefault('attendance', {}).setdefault(sid, {})[date] = status
        save_db(self.controller.db)
        messagebox.showinfo("Registro", "Asistencia registrada correctamente.")
        self.entry_id.delete(0, 'end')
        self.entry_date.delete(0, 'end')
        self.entry_status.delete(0, 'end')
        self.load_attendances()

    def load_attendances(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        # For simplicity, show attendances for the last entered ID or all if none
        # This is a basic implementation; could be enhanced with a selector
        attend_all = {}
        for sid, data in self.controller.db.get('attendance', {}).items():
            attend_all.update(data)
        sorted_attend = sorted(attend_all.items(), key=lambda x: x[0], reverse=True)[:10]  # Last 10 entries
        for date, stat in sorted_attend:
            self.tree.insert('', 'end', values=(date, stat))

class BoletinFrame(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        ttk.Label(self, text="Generar Boletín", font=("Segoe UI", 12)).pack(anchor='w', pady=5)

        frame = ttk.Frame(self, padding=10)
        frame.pack(anchor='nw')

        ttk.Label(frame, text="ID estudiante:").grid(row=0, column=0, sticky='e')
        self.entry_id = ttk.Entry(frame, width=20)
        self.entry_id.grid(row=0, column=1, pady=2)

        ttk.Button(frame, text="Generar", command=self.generate).grid(row=1, column=1, pady=8, sticky='w')

        # Use a scrolled text widget for better display
        text_frame = ttk.Frame(self)
        text_frame.pack(fill='both', expand=True, padx=5, pady=5)
        self.text = tk.Text(text_frame, height=20, wrap='word', font=("Consolas", 10))
        scrollbar = ttk.Scrollbar(text_frame, orient='vertical', command=self.text.yview)
        self.text.configure(yscrollcommand=scrollbar.set)
        self.text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

    def generate(self):
        sid = self.entry_id.get().strip()
        student = self.controller.db.get('students', {}).get(sid)
        if not student:
            messagebox.showwarning("Validación", "Estudiante no registrado.")
            return

        grades = self.controller.db.get('grades', {}).get(sid, {})
        attend = self.controller.db.get('attendance', {}).get(sid, {})

        avg = None
        if grades:
            avg = sum(grades.values()) / len(grades)

        self.text.delete('1.0', 'end')
        self.text.insert('end', "Boletín Académico\n\n")
        self.text.insert('end', f"Alumno: {student.get('name')}\nGrado: {student.get('grade')}\n\n")

        self.text.insert('end', "📘 Calificaciones:\n")
        if grades:
            for s, n in sorted(grades.items()):  # Sort subjects alphabetically
                self.text.insert('end', f" - {s}: {n:.2f}\n")
            if avg is not None:
                self.text.insert('end', f"\nPromedio: {avg:.2f}/5.0\n")
        else:
            self.text.insert('end', "No hay calificaciones.\n")

        self.text.insert('end', "\n📅 Asistencia:\n")
        if attend:
            total_days = len(attend)
            present = sum(1 for s in attend.values() if s == 'P')
            percentage = (present / total_days * 100) if total_days > 0 else 0
            self.text.insert('end', f"Porcentaje de asistencia: {percentage:.1f}%\n\n")
            for d, s in sorted(attend.items()):
                self.text.insert('end', f" - {d}: {s}\n")
        else:
            self.text.insert('end', "No hay registros de asistencia.\n")

if __name__ == '__main__':
    app = App()
    app.mainloop()
