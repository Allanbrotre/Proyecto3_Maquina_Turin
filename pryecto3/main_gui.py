import tkinter as tk
from tkinter import ttk, font

from Maquina_Turin import Maquina_Turin

class TuringApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Máquina de Turing")
        self.root.geometry("800x400")

        
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Arial', 12))
        self.style.configure('TButton', font=('Arial', 10, 'bold'))
        self.style.configure('Result.TLabel', font=('Arial', 16, 'bold'))

        #Transiciones#
        # --- Transiciones para (a|b)*abb 
        
        transitions_abb = {
            ('q0', 'a'): ('q0', 'a', 'R'), ('q0', 'b'): ('q0', 'b', 'R'),
            ('q0', 'B'): ('q1', 'B', 'L'), ('q1', 'b'): ('q2', 'b', 'L'),
            ('q1', 'a'): ('q_reject', 'a', 'R'), ('q1', 'B'): ('q_reject', 'B', 'R'),
            ('q2', 'b'): ('q3', 'b', 'L'), ('q2', 'a'): ('q_reject', 'a', 'R'),
            ('q2', 'B'): ('q_reject', 'B', 'R'), ('q3', 'a'): ('q4', 'a', 'L'),
            ('q3', 'b'): ('q_reject', 'b', 'R'), ('q3', 'B'): ('q_reject', 'B', 'R'),
            ('q4', 'a'): ('q4', 'a', 'L'), ('q4', 'b'): ('q4', 'b', 'L'),
            ('q4', 'B'): ('q_accept', 'B', 'R'),
        }

        # --- Transiciones para 1(01)*0 
        transitions_1010 = {
            ('q0', '1'): ('q1', '1', 'R'), ('q0', '0'): ('q_reject', '0', 'R'),
            ('q0', 'B'): ('q_reject', 'B', 'R'), ('q1', '0'): ('q2', '0', 'R'),
            ('q1', '1'): ('q_reject', '1', 'R'), ('q1', 'B'): ('q_reject', 'B', 'R'),
            ('q2', '1'): ('q3', '1', 'R'), ('q2', 'B'): ('q_accept', 'B', 'R'),
            ('q2', '0'): ('q_reject', '0', 'R'), ('q3', '0'): ('q2', '0', 'R'),
            ('q3', '1'): ('q_reject', '1', 'R'), ('q3', 'B'): ('q_reject', 'B', 'R'),
        }

        # --- Transiciones para (a+b)*a(a+b)* 
        transitions_at_least_one_a = {
            ('q0', 'b'): ('q0', 'b', 'R'), ('q0', 'a'): ('q1', 'a', 'R'),
            ('q0', 'B'): ('q_reject', 'B', 'R'), ('q1', 'a'): ('q1', 'a', 'R'),
            ('q1', 'b'): ('q1', 'b', 'R'), ('q1', 'B'): ('q_accept', 'B', 'R'),
        }
        
        # 2. DICCIONARIO DE MÁQUINAS DISPONIBLES
        
        self.machines = {
            # (Expresión Regular 1)
            "0*1*": Maquina_Turin(
                transitions={
                    ('q0', '0'): ('q0', '0', 'R'), ('q0', '1'): ('q1', '1', 'R'),
                    ('q0', 'B'): ('q_accept', 'B', 'R'), ('q1', '1'): ('q1', '1', 'R'),
                    ('q1', 'B'): ('q_accept', 'B', 'R'), ('q1', '0'): ('q_reject', '0', 'R'),
                },
                initial_state='q0',
                final_states={'q_accept'},
                reject_state='q_reject'
            ),
            # (Expresión Regular 2)
            "(ab)*": Maquina_Turin(
                transitions={
                    ('q0', 'a'): ('q1', 'a', 'R'), ('q0', 'B'): ('q_accept', 'B', 'R'),
                    ('q0', 'b'): ('q_reject', 'b', 'R'), ('q1', 'b'): ('q0', 'b', 'R'),
                    ('q1', 'a'): ('q_reject', 'a', 'R'), ('q1', 'B'): ('q_reject', 'B', 'R'),
                },
                initial_state='q0',
                final_states={'q_accept'},
                reject_state='q_reject'
            ),
            # (Expresión Regular 3)
            "(a|b)*abb": Maquina_Turin(
                transitions=transitions_abb,
                initial_state='q0',
                final_states={'q_accept'},
                reject_state='q_reject'
            ),
            # (Expresión Regular 4)
            "1(01)*0": Maquina_Turin(
                transitions=transitions_1010,
                initial_state='q0',
                final_states={'q_accept'},
                reject_state='q_reject'
            ),
            # (Expresión Regular 5)
            "(a+b)*a(a+b)*": Maquina_Turin(
                transitions=transitions_at_least_one_a,
                initial_state='q0',
                final_states={'q_accept'},
                reject_state='q_reject'
            )
        }
        
        # 3. CONFIGURACIÓN DE LA APP
        self.tm = None 
        self.tape_labels = [] 
        self.simulation_speed = 500 
        
        self.create_widgets()

    def create_widgets(self):
        """Crea todos los controles de la GUI."""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # --- Fila de Controles ---
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=10)

        ttk.Label(control_frame, text="Cadena de Entrada:").pack(side=tk.LEFT, padx=5)
        self.entry_string = ttk.Entry(control_frame, width=30, font=('Arial', 12))
        self.entry_string.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        self.machine_var = tk.StringVar()
        machine_options = list(self.machines.keys())
        self.machine_var.set(machine_options[0]) 
        
        ttk.Label(control_frame, text="Exp. Regular:").pack(side=tk.LEFT, padx=5)
        machine_menu = ttk.OptionMenu(control_frame, self.machine_var, machine_options[0], *machine_options)
        machine_menu.pack(side=tk.LEFT, padx=5)

        self.run_button = ttk.Button(control_frame, text="Ejecutar (Auto)", command=self.start_simulation)
        self.run_button.pack(side=tk.LEFT, padx=5)

        self.step_button = ttk.Button(control_frame, text="Paso a Paso", command=self.run_step_manual)
        self.step_button.pack(side=tk.LEFT, padx=5)
        
        self.reset_button = ttk.Button(control_frame, text="Reset", command=self.reset_simulation)
        self.reset_button.pack(side=tk.LEFT, padx=5)

        # --- Fila de Estado ---
        state_frame = ttk.Frame(main_frame, padding="10")
        state_frame.pack(fill=tk.X)
        
        ttk.Label(state_frame, text="Estado Actual:", font=('Arial', 12, 'bold')).pack(side=tk.LEFT)
        self.state_label = ttk.Label(state_frame, text="N/A", font=('Arial', 12))
        self.state_label.pack(side=tk.LEFT, padx=10)

        # --- Fila de Visualización de la Cinta ---
        self.tape_frame = ttk.Frame(main_frame, padding="20")
        self.tape_frame.pack(fill=tk.BOTH, expand=True)
        self.tape_canvas = tk.Canvas(self.tape_frame, background='#ffffff', highlightthickness=0)
        self.tape_canvas.pack(fill=tk.BOTH, expand=True)
        
        # --- Fila de Resultado ---
        result_frame = ttk.Frame(main_frame, padding="10")
        result_frame.pack(fill=tk.X)
        self.result_label = ttk.Label(result_frame, text="", style='Result.TLabel', anchor='center')
        self.result_label.pack(fill=tk.X, expand=True)

    # 4. FUNCIONES DE LÓGICA DE LA APP
    

    def _update_tape_display(self):
        """Dibuja la cinta y el cabezal en el Canvas."""
        self.tape_canvas.delete("all") 
        
        cell_width = 40
        cell_height = 40
        y_pos = (self.tape_canvas.winfo_height() / 2) - (cell_height / 2)
        

        center_x = self.tape_canvas.winfo_width() / 2
        
        head_pos = self.tm.head_position if self.tm else 0
        
        start_pos = head_pos - 10
        end_pos = head_pos + 10
        
        tape_font = font.Font(family='Arial', size=16, weight='bold')
        
        for i in range(start_pos, end_pos + 1):
            symbol = self.tm.tape[i] if self.tm else self.machines["0*1*"].blank_symbol
            x_pos = center_x + (i - head_pos) * cell_width

            
            self.tape_canvas.create_rectangle(x_pos, y_pos, x_pos + cell_width, y_pos + cell_height, 
                                              outline='#aaa', fill='#f9f9f9')
            
            self.tape_canvas.create_text(x_pos + cell_width/2, y_pos + cell_height/2, 
                                         text=symbol, font=tape_font, fill='#333')

            
            if self.tm and i == self.tm.head_position:
                self.tape_canvas.create_polygon(
                    x_pos + cell_width/2 - 10, y_pos - 15,
                    x_pos + cell_width/2 + 10, y_pos - 15,
                    x_pos + cell_width/2, y_pos - 5,
                    fill='red', outline='black'
                )

    def _update_display(self):
        """Actualiza la etiqueta de estado y la cinta."""
        if self.tm:
            self.state_label.config(text=f"{self.tm.current_state} (Paso: {self.tm.step_count})")
        else:
            self.state_label.config(text="N/A")
        self._update_tape_display()
        self.root.update_idletasks() 

    def _update_result(self):
        """Muestra el resultado final de la simulación."""
        if self.tm and self.tm.is_accepted():
            self.result_label.config(text="CADENA ACEPTADA", foreground="green")
        else:
            self.result_label.config(text="CADENA RECHAZADA", foreground="red")
        
        
        self.run_button.config(state=tk.NORMAL)
        self.step_button.config(state=tk.NORMAL)
        self.reset_button.config(state=tk.NORMAL)

    def _run_step_auto(self):
        """El 'corazón' del bucle de simulación automática."""
        if self.tm and not self.tm.is_halted():
            self.tm.step()
            self._update_display()
            
            self.root.after(self.simulation_speed, self._run_step_auto)
        else:
            
            self._update_result()

    def run_step_manual(self):
        """Ejecuta solo un paso (botón 'Paso a Paso')."""
        if not self.tm:
            self.start_simulation(run_auto=False) 
            return 
        
        if self.tm and not self.tm.is_halted():
            self.tm.step()
            self._update_display()
            if self.tm.is_halted():
                self._update_result()
        elif self.tm and self.tm.is_halted():
            self._update_result() 

    def start_simulation(self, run_auto=True):
        """Prepara e inicia una nueva simulación."""
        self.run_button.config(state=tk.DISABLED)
        self.step_button.config(state=tk.DISABLED)

        input_string = self.entry_string.get()
        selected_machine_name = self.machine_var.get()
        
        if selected_machine_name not in self.machines:
            print(f"Error: Máquina '{selected_machine_name}' no encontrada.")
            self.reset_simulation()
            return

        self.tm = self.machines[selected_machine_name]
        
        self.tm.initialize_tape(input_string)
        self.result_label.config(text="") 
        self._update_display()

        if run_auto:
            self.root.after(self.simulation_speed, self._run_step_auto)
        else:
            self.step_button.config(state=tk.NORMAL)

    def reset_simulation(self):
        """Limpia la simulación y la interfaz."""
        self.tm = None
        self.tape_canvas.delete("all")
        self.state_label.config(text="N/A")
        self.result_label.config(text="")
        
        self.run_button.config(state=tk.NORMAL)
        self.step_button.config(state=tk.NORMAL)
        
        self._update_display()



# 5. ARRANQUE DE LA APLICACIÓN
if __name__ == "__main__":
    main_root = tk.Tk()
    app = TuringApp(main_root)
    app.reset_simulation() 
    main_root.mainloop()