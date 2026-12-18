from unit import Metric, Imperial

class Calculator:
    def __init__(self, unit_system):
        self.unit_system = unit_system

    def get_text_height(self, desired_text_height):
        if isinstance(desired_text_height, str) and isinstance(self.unit_system, Imperial):
            try:
                desired_text_height = self.unit_system.inches_convert(desired_text_height)
            except:
                raise TypeError("Oups... Le format est invalide.")
        
        if desired_text_height <= 0:
            raise ValueError("La hauteur doit être suppérieure a zéro.")            
        
        scale_factor = self.unit_system.drawing_unit / self.unit_system.paper_unit
        autocad_height = desired_text_height * scale_factor
        
        return self.unit_system.format_output(autocad_height)
   