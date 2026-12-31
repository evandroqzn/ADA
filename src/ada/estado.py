from dataclasses import dataclass
from enum import StrEnum

class StatusADA(StrEnum):
    PRONTA = "pronta"
    OUVINDO = "ouvindo"
    PROCESSANDO = "processando"

@dataclass
class NucleoADA:
    status: StatusADA = StatusADA.PRONTA
    
    def iniciar_escuta(self):
        if self.status != StatusADA.PRONTA:
            raise ValueError("A ADA não está pronta para ouvir.")    
        
        self.status = StatusADA.OUVINDO
