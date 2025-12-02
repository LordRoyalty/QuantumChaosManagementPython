class QuantumCollapseError(Exception):
    def __init__(self, object_id):
        self.message = f"CRITICAL WARNING: Object {object_id} lost stability! QUANTUM COLLAPSE IMMINENT! (GAME OVER)"
        super().__init__(self.message)
