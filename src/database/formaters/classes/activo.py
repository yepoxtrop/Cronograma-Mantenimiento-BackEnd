from datetime import datetime
from decimal import Decimal

class Activo():
    
    _LISTA_MARCAS_GENERICAS = [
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

    _LISTA_SIN_MARCA = [
        '-',
        '',
        'Prueba',
        'S/N',
        'N/A',
        'Aa',
        'Pulpo 8',
        'Wrieless- N Adapter'
    ]

    _NORMALIZACION_MARCAS = {
        'Grandstreem': 'Grandstream'.title(),
        'Fortigate': 'Fortinet'.title(),
        'Sat': 'SAT PCS'.title(),
        'Safety Mark': 'Delta Electronics'.title(),
        'Qcom24 Puertos': 'Delta Electronics'.title(),
        'Trednet 48 \u00c2\u00a8Puertos': 'Trednet'.title(),
        'Trednet 48 \u00a8Puertos': 'Trednet'.title(),
        'Alcatel Lucent 48P': 'Trednet'.title(),
        'Alcatel Lucent 24P': 'Trednet'.title(),
        'Epson Stylus Office Tx300F': 'Epson'.title(),
        'Tudson 2Tb': 'Tudson'.title(),
        'Lf': 'Lg'.title(),
        'Jawan Tech': 'Jawan'.title(),
        'Logitec': 'Logitech'.title(),
        'Tp-Link 24 Puertos': 'TP-Link'.title(),
        'Tplink': 'TP-Link'.title(),
        'Tp-Link 16 Puertos': 'TP-Link'.title(),
        'D-Link 16 Puertos': 'D-Link'.title(),
        'Tp-Link 48 Puertos': 'TP-Link'.title(),
        'D-Link24 Puertos': 'D-Link'.title(),
    }
    
    _LISTA_FALLOS_DELL =  ['Dell Inc.', 'Del' , 'Delll']
    
    _LISTA_FALLOS_LENOVO = ['Lenvo', 'Lenov', 'Thinkpad']
    
    _LIST_FALLOS_TP_LINK = ['Tplink', 'Tp-Link 16 Puertos' , 'Tp-Link 24 Puertos', 'Tp-Link 48 Puertos']
    
    _LIST_FALLOS_D_LINK = ['D-Link24 Puertos', 'D-Link 16 Puertos']
    
    _LISTA_SIN_MODELOS = [
        '',
        '-',
        'N/A',
        'NA',
        'S/N',
        'Prueba',
        '0',
        '.',
        'GENERIC',
        'NO APLICA'
    ]

    _LISTA_MODELOS_HP_A_CORREGIR = [
        'Hp P2035', 
        '3Com 24 Puertos', 
        '3Com 48P', 
        'Hp Pro 400', 
        'Hp Pro Mfp M127Fn', 
        'Hp S1933', 
        'Hp Compaq Le1711', 
        'Hp Prodesk', 
        'Hp M3035Xs', 
        'Hp M3035Xs', 
        'Hp Pro 8500 Wireless', 
        'Hp Laserjet P2035', 
        'Hp 240 G4'
    ]

    _LISTA_MODELOS_RICOH_A_CORREGIR = [
        'Ricoh Aficio Mp 201', 
        'Ricoh 201', 
        'Ricoh 8000', 
        'Ricoh 4000', 
        'Ricoh Mpc401'
    ]
    
    def __init__(
        self,
        id: int,
        tipo_id: int|None = None,
        modelo_id: int|None = None,
        descripcion: str|None = None,
        serial: str|None = None,
        placa: str|None = None,
        sede_ref_id: int|None = None,
        estado_id: int|None = None,
        esVisible: bool = True,
        observacion: str|None = None,
        direccion_fotos_referencia: str|None = None,
        tecnico_id: int|None = None,
        fecha_compra: datetime.date|None = None,
        valor_compra: Decimal|float|int|None = None,
        vida_util: int|None = None,
        garantia_fin: datetime.date|None = None,
    ):
        self.id = id
        self.tipo_id = tipo_id
        self.modelo_id = modelo_id
        self.descripcion = descripcion
        self.serial = serial
        self.placa = placa
        self.sede_ref_id = sede_ref_id
        self.estado_id = estado_id
        self.esVisible = esVisible
        self.observacion = observacion
        self.direccion_fotos_referencia = direccion_fotos_referencia
        self.tecnico_id = tecnico_id
        self.fecha_compra = fecha_compra
        self.valor_compra = valor_compra
        self.vida_util = vida_util
        self.garantia_fin = garantia_fin

    def __str__(self):
        return (
            f"""Activo
            - id={self.id}
            - tipo_id={self.tipo_id}
            - modelo_id={self.modelo_id}
            - descripcion={self.descripcion!r}
            - serial={self.serial!r}
            - placa={self.placa!r}
            - sede_ref_id={self.sede_ref_id}
            - estado_id={self.estado_id}
            - esVisible={self.esVisible}
            - observacion={self.observacion!r}
            - direccion_fotos_referencia={self.direccion_fotos_referencia!r}
            - tecnico_id={self.tecnico_id}
            - fecha_compra={self.fecha_compra!r}
            - valor_compra={self.valor_compra!r}
            - vida_util={self.vida_util}
            - garantia_fin={self.garantia_fin!r}
            """
        )