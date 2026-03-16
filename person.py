class person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    def set_age(self, age):
        try:
            self.__age = int(age)
        except ValueError:
            print("Error la edad debe ser un numero entero")
    def grade(self):
        return "hola" + self.name


    def __str__(self):
        return "Me llamo " + self.name + " y tengo " + str(self.__age) + " años"