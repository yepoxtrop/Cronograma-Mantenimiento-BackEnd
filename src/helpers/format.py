import csv;
import os;

contador = 1
dict_areas = {}
dict_sedes = {}
dict_proyectos = {}
dict_marcas = {}

# Areas
with open('./data/areas.csv', 'r',encoding='utf-8') as file:
    reader = csv.reader(file)
    row_cont = 0
    for row in reader:
        if row_cont > 0:
            dict_areas[row[0]] = contador
            contador += 1
        else:
            dict_areas[row[0]] = row[0]
        row_cont += 1
    contador = 1

# Sedes
with open('./data/sedes.csv', 'r',encoding='utf-8') as file:
    reader = csv.reader(file)
    row_cont = 0
    for row in reader:
        if row_cont > 0:
            dict_sedes[row[1]] = contador
            contador += 1
        else:
            dict_sedes[row[1]] = row[1]
        row_cont += 1
    contador = 1
    
# proyectos 
with open('./data/proyectos.csv', 'r',encoding='utf-8') as file:
    reader = csv.reader(file)
    row_cont = 0
    for row in reader:
        if row_cont > 0:
            dict_proyectos[row[1]] = contador
            contador += 1
        else:
            dict_proyectos[row[1]] = row[1]
        row_cont += 1
    contador = 1

# marcas#
with open('./data/marcas_pc.csv', 'r',encoding='utf-8') as file:
    reader = csv.reader(file)
    row_cont = 0
    for row in reader:
        if row_cont > 0:
            dict_marcas[row[0]] = contador
            contador += 1
        else:
            dict_marcas[row[0]] = row[0]
        row_cont += 1
    contador = 1
print(dict_marcas)

with open('./data/computadores.csv', 'r',encoding='utf-8') as file:
    reader = csv.reader(file)
    new_list_computadores = []
    for row in reader:
        if row[6] in dict_areas and row[5] in dict_sedes and row[4] in dict_proyectos:
            row[6] = dict_areas[row[6]]
            row[5] = dict_sedes[row[5]]
            row[4] = dict_proyectos[row[4]]
            if row[2] in dict_marcas:
                row[2] = dict_marcas[row[2]]
            else:
                print(f"Marca no encontrada: {row[2]}")
                row[2] = None
            new_list_computadores.append(row)
        contador += 1
        
    with open('./data/computadores_nuevo.csv', 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(new_list_computadores)

