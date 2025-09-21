import math
def rectangulo(base,altura):
        area = base * altura
        perimetro = 2 * (base + altura)
        return f'El area es {area} \nEl perimetro es {perimetro}'

def triangulo(base,altura):
        area=(base*altura)/2
        hipotenusa=math.sqrt(pow(base,2)+pow(altura,2))
        perimetro= base+altura+hipotenusa
        return f'El area es {area} \nEl perimetro es {perimetro}'

def circulo (radio,nulo):
        area=math.pi*(radio**2)
        perimetro=math.pi*(2*radio)
        return f'El area es {area} \nEl perimetro es {perimetro}'
