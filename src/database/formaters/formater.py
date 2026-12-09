from .functions import *

marcas = format_marca(path='D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\activos.csv')

modelos = format_modelo(path='D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\activos.csv', list_marcas=marcas)

estado_activo = format_estado_activo(
    'D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\estados_activos.csv'
)

tipos_activos = format_tipo_activo(
    path='D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\tipos_activos.csv'
)

sedes = format_sede(
    'D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\sedes.csv'
)

activos = format_activo(
    path='D:\\PROYECTOS\\EN_PROCESO\\Cronograma-Mantenimiento-BackEnd\\src\\database\\data\\Export\\activos.csv',
    lis_marcas=marcas,
    list_modelos=modelos,
    list_estados=estado_activo,
    list_tipos=tipos_activos,
)

print(len(modelos))
for tipo_activo in activos:
    print(tipo_activo)