class Teacher:
    def __init__(self, name=None, subject=None):
        self.name = name
        self.subject = subject

    @classmethod
    def from_string(cls, string_data):
        name, subject = string_data.split(',')
        return cls(name, subject)
    
    def self_from_string(self, string_data):
        name, subject = string_data.split(',')
        return name, subject
    
