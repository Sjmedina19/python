from person import person
class Student(person):
    def __init__(self, name, age, grade, score, code):
        super().__init__(name, age)
        self.grade = grade
        self.__score = score
        self.code = code
    def avg_score(self, score1, score2,score3):
        try:
            total = float(score1) + float(score2) + float(score3)
            total = total / 0
            return total
        except ZeroDivisionError:
            print("Error no se puede dividir entre cero")
        except ValueError:
            print("Error las calificaciones deben ser numeros")
        

    