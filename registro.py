class Empleo:
    def __init__(self, code, job, type, exp, salary):
        self.code = code
        self.job = job
        self.type = type
        self.exp = exp
        self.salary = salary

    def __str__(self):
        return f"|Codigo de empleo: {self.code}|Puesto {self.job}|Tipo de empleo: {self.type}|Experiencia requerida: {self.exp}|Salario: {self.salary}|"