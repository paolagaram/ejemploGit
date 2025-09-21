import pandas as pd

from figuras import rectangulo
from figuras import triangulo
from figuras import circulo

df = pd.read_csv("figuras.csv")
print ("El archivo ha sido leido")

for index, row in df.iterrows():
        if row ['FIGURA']=='r':
                 print (f"Fila {index}: FIGURA={row['FIGURA']}, Base={row['MEDIDA1']}, Altura={row['MEDIDA2']}")
                 base=row['MEDIDA1']
                 altura=row['MEDIDA2']
                 print(rectangulo(base,altura))
        elif row['FIGURA']=='c':
                 print (f"Fila{index}: FIGURA={row['FIGURA']}, Radio={row['MEDIDA1']}") 
                 radio=row['MEDIDA1']
                 nulo=row['MEDIDA2']
                 print(circulo(radio,nulo))
        elif row['FIGURA']=='t':
                 print(f"Fila {index}: FIGURA={row['FIGURA']}, Base={row['MEDIDA1']}, Altura={row['MEDIDA2']}")
                 base=row['MEDIDA1']
                 altura=row['MEDIDA2']
                 print(triangulo(base,altura))

