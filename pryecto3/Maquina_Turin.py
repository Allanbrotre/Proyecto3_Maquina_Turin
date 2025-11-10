
from collections import defaultdict

class Maquina_Turin:
    """
    Implementa el 'motor' lógico de la Máquina de Turing.
    Esta versión está diseñada para ser controlada por una GUI u otro script.
    """
    
    def __init__(self, transitions, initial_state, final_states,
                 blank_symbol='B', reject_state='q_reject'):
        
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states
        self.blank_symbol = blank_symbol
        self.reject_state = reject_state
        
        self.tape = defaultdict(lambda: self.blank_symbol)
        self.head_position = 0
        self.current_state = initial_state
        self.step_count = 0

    def initialize_tape(self, input_string):
        """Limpia la cinta y carga la nueva cadena de entrada."""
        self.tape = defaultdict(lambda: self.blank_symbol)
        for i, symbol in enumerate(input_string):
            self.tape[i] = symbol
        self.head_position = 0
        self.current_state = self.initial_state
        self.step_count = 0

    def step(self):
        """Ejecuta un solo paso de la simulación."""
        
        if self.is_halted():
            return False 

        current_symbol = self.tape[self.head_position]
        transition_key = (self.current_state, current_symbol)
        
        if transition_key in self.transitions:
            
            new_state, write_symbol, move_dir = self.transitions[transition_key]
            self.tape[self.head_position] = write_symbol
            
            if move_dir == 'R':
                self.head_position += 1
            elif move_dir == 'L':
                self.head_position -= 1
                
            self.current_state = new_state
        else:
            self.current_state = self.reject_state
            
        self.step_count += 1
        return True 

    def is_halted(self):
        """Verifica si la máquina ha llegado a un estado final (aceptación o rechazo)."""
        return self.current_state in self.final_states or self.current_state == self.reject_state

    def is_accepted(self):
        """Verifica si la máquina está en un estado de aceptación."""
        return self.current_state in self.final_states