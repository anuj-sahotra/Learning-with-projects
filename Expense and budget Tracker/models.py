class Expense:
    """ One Expense Entry."""
    
    def __init__(self, category, rupees, spent_on, note=""):
        self.category = category
        self.rupees = rupees
        self.spent_on = spent_on
        self.note = note