import csv;

ESTADOS = {}
MARCAS = {}
MODELOS = {}
ACTIVOS = {}
LISTA_MARCAS_GENERICAS = [
    'Generic',
    'Generico',
    'Practica',
    'Iso',
    'Telefono',
    'Alfa Next',
    'Alfa Afanex',
    'Rohs',
    'Hub',
    'Toma',
    'Wyze',
    'Liteon',
    'Earrcock',
]

LISTA_SIN_MARCA = [
    '-',
    '',
    'Prueba',
    'S/N',
    'N/A',
    'Aa',
]

# Estados
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Estados.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    for row in reader:
        ESTADOS[row[1].title()] = (row[0], row[2])
    
# Marcas
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Marcas.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    for row in reader:
        MARCAS[row[1].title()] = (row[0], row[2])
    
# Modelos
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Modelos.csv', 'r', encoding='utf-8') as file:
    reader = csv.reader(file, delimiter=';')
    next(reader)  # Skip the header row
    cont = 1
    for row in reader:
        if MARCAS.get(row[0].title().strip().strip()):
            model = row[1].replace(row[0].title().strip(), '').strip()
            MODELOS[model] = (MARCAS[row[0].title().strip()][0])
            
        else:
            if row[0].title().strip() in LISTA_SIN_MARCA:
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Sin marca'.title()][0])
            elif row[0].title().strip() in LISTA_MARCAS_GENERICAS:
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Generica'.title()][0])

            elif row[0].title().strip() == 'Lf':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Lg'.title()][0])
            elif row[0].title().strip() == 'Lenvo':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Lenovo'.title()][0])
            elif row[0].title().strip() == 'Lenov':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Lenovo'.title()][0])
            elif row[0].title().strip() == 'Dell Inc.':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Dell'.title()][0])
            elif row[0].title().strip() == 'Del':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Dell'.title()][0])
            elif row[0].title().strip() == 'Delll':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Dell'.title()][0])
            elif row[0].title().strip() == 'Jawan Tech':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Jawan'.title()][0])
            elif row[0].title().strip() == 'Logitec':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Logitech'.title()][0])
            elif row[0].title().strip() == 'Grandstreem':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Grandstream'.title()][0])
            elif row[0].title().strip() == 'Thinkpad':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Lenovo'.title()][0])
            elif row[0].title().strip() == 'Tplink':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['TP-Link'.title()][0])
            elif row[0].title().strip() == 'Fortigate':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Fortinet'.title()][0])
            elif row[0].title().strip() == 'Sat':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['SAT PCS'.title()][0])
            elif row[0].title().strip() == 'Hp P2035':
                model = 'LaserJet P2035'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() in ('3Com 24 Puertos', '3Com 48P'):
                model = '3Com'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Tp-Link 16 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['TP-Link'.title()][0])
            elif row[0].title().strip() == 'Tp-Link 24 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['TP-Link'.title()][0])
            elif row[0].title().strip() == 'Tp-Link 48 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['TP-Link'.title()][0])
            elif row[0].title().strip() == 'D-Link24 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['D-Link'.title()][0])
            elif row[0].title().strip() == 'D-Link 16 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['D-Link'.title()][0])
            elif row[0].title().strip() == 'Ricoh 201':
                model = '201'
                MODELOS[model] = (MARCAS['Ricoh'.title()][0])
            elif row[0].title().strip() == 'Ricoh Aficio Mp 201':
                model = 'Aficio MP 201'
                MODELOS[model] = (MARCAS['Ricoh'.title()][0])
            elif row[0].title().strip() == 'Ricoh 8000':
                model = '8000'
                MODELOS[model] = (MARCAS['Ricoh'.title()][0])
            elif row[0].title().strip() == 'Ricoh 4000':
                model = '4000'
                MODELOS[model] = (MARCAS['Ricoh'.title()][0])
            elif row[0].title().strip() == 'Ricoh Mpc401':
                model = 'MPC401'
                MODELOS[model] = (MARCAS['Ricoh'.title()][0])
            elif row[0].title().strip() == 'Hp Pro 400' :
                model = 'LaserJet Pro 400'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp Pro Mfp M127Fn':
                model = 'LaserJet Pro M127fn'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp S1933':
                model = 'S1933'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp Compaq Le1711':
                model = 'Compaq Le1711'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp Prodesk':
                model = 'Prodesk 600 G1'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp M3035Xs':
                model = 'LaserJet M3035xs'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp Pro 8500 Wireless':
                model = 'Officejet Pro 8500 Wireless'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp Laserjet P2035':
                model = 'Laserjet P2035'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Hp 240 G4':
                model = 'Notebook 240 G4'
                MODELOS[model] = (MARCAS['Hp'.title()][0])
            elif row[0].title().strip() == 'Safety Mark':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Delta Electronics'.title()][0])
            elif row[0].title().strip() == 'Qcom24 Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['Delta Electronics'.title()][0])
            elif row[0].title().strip() == 'Trednet 48 Â¨Puertos':
                model = 'Sin modelo'
                MODELOS[model] = (MARCAS['Trednet'.title()][0])
            elif row[0].title().strip() in ('Alcatel Lucent 48P', 'Alcatel Lucent 24P'):
                model = 'Lucent'
                MODELOS[model] = (MARCAS['Trednet'.title()][0])
            elif row[0].title().strip() == 'Pulpo 8':
                model = 'PoE'
                MODELOS[model] = (MARCAS['Sin Marca'.title()][0])
            elif row[0].title().strip() == 'Epson Stylus Office Tx300F':
                model = 'Stylus Office Tx300F'
                MODELOS[model] = (MARCAS['Epson'.title()][0])
            elif row[0].title().strip() == 'Tudson 2Tb':
                model = 'Ssd'
                MODELOS[model] = (MARCAS['Tudson'.title()][0])
            elif row[0].title().strip() == 'Wrieless- N Adapter':
                model = row[1].replace(row[0].title().strip(), '').strip()
                MODELOS[model] = (MARCAS['Sin Marca'.title()][0])
            else:
                print (f"{cont}.No existe la marca: ", row[0].title().strip())
                cont += 1
                
with open('D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Modelos_Modificados.csv', 'w', encoding='utf-8', newline='') as file:
    list_models = []
    for clave, valor in MODELOS.items():
        list_models.append([valor[0], clave])
    escritor = csv.writer(file, delimiter=';', quotechar='"', quoting=csv.QUOTE_MINIMAL)
    escritor.writerows(list_models)
    print(list_models)