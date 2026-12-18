from importlib import import_module
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .area import Area
    from .area_supervisor import AreaSupervisor
    from .arl import Arl
    from .auditoria_detalle import AuditoriaDetalle
    from .auditoria_evento import AuditoriaEvento
    from .banco import Banco
    from .cargo import Cargo
    from .ciudad import Ciudad
    from .contrato import Contrato
    from .contrato_archivo import ContratoArchivo
    from .contrato_arl_historico import ContratoArlHistorico
    from .contrato_banco_historico import ContratoBancoHistorico
    from .contrato_cargo_historico import ContratoCargoHistorico
    from .contrato_eps_historico import ContratoEpsHistorico
    from .contrato_estado_historico import ContratoEstadoHistorico
    from .contrato_fondo_cesantia_historico import ContratoFondoCesantiaHistorico
    from .contrato_fondo_pension_historico import ContratoFondoPensionHistorico
    from .contrato_novedad import ContratoNovedad
    from .contrato_novedad_archivo import ContratoNovedadArchivo
    from .contrato_otrosi import ContratoOtrosi
    from .contrato_plantilla import ContratoPlantilla
    from .contrato_plantilla_version import ContratoPlantillaVersion
    from .contrato_sede import ContratoSede
    from .contrato_supervisor import ContratoSupervisor
    from .cuenta_cobro import CuentaCobro
    from .cuenta_cobro_archivo import CuentaCobroArchivo
    from .cuenta_cobro_detalle import CuentaCobroDetalle
    from .cuenta_cobro_estado_historico import CuentaCobroEstadoHistorico
    from .departamento import Departamento
    from .empresa import Empresa
    from .eps import Eps
    from .estado import Estado
    from .estado_civil import EstadoCivil
    from .fondo import Fondo
    from .genero import Genero
    from .horario import Horario
    from .horario_break import HorarioBreak
    from .horario_detalle import HorarioDetalle
    from .log_aplicacion import LogAplicacion
    from .log_login import LogLogin
    from .notificacion import Notificacion
    from .notificacion_log import NotificacionLog
    from .otrosi_archivo import OtrosiArchivo
    from .pais import Pais
    from .parametro_sistema import ParametroSistema
    from .persona import Persona
    from .persona_archivos import PersonaArchivos
    from .persona_contacto import PersonaContacto
    from .persona_contrato_historico import PersonaContratoHistorico
    from .persona_emergencia import PersonaEmergencia
    from .persona_empresa_historico import PersonaEmpresaHistorico
    from .persona_identidad import PersonaIdentidad
    from .remuneracion import Remuneracion
    from .remuneracion_concepto import RemuneracionConcepto
    from .sede import Sede
    from .supervisor_empresa import SupervisorEmpresa
    from .tipo_contrato import TipoContrato
    from .tipo_identificacion import TipoIdentificacion
    from .tipo_novedad import TipoNovedad
    from .tipo_relacion_contractual import TipoRelacionContractual

__all__ = (
    "Area",
    "AreaSupervisor",
    "Arl",
    "AuditoriaDetalle",
    "AuditoriaEvento",
    "Banco",
    "Cargo",
    "Ciudad",
    "Contrato",
    "ContratoArchivo",
    "ContratoArlHistorico",
    "ContratoBancoHistorico",
    "ContratoCargoHistorico",
    "ContratoEpsHistorico",
    "ContratoEstadoHistorico",
    "ContratoFondoCesantiaHistorico",
    "ContratoFondoPensionHistorico",
    "ContratoNovedad",
    "ContratoNovedadArchivo",
    "ContratoOtrosi",
    "ContratoPlantilla",
    "ContratoPlantillaVersion",
    "ContratoSede",
    "ContratoSupervisor",
    "CuentaCobro",
    "CuentaCobroArchivo",
    "CuentaCobroDetalle",
    "CuentaCobroEstadoHistorico",
    "Departamento",
    "Empresa",
    "Eps",
    "Estado",
    "EstadoCivil",
    "Fondo",
    "Genero",
    "Horario",
    "HorarioBreak",
    "HorarioDetalle",
    "LogAplicacion",
    "LogLogin",
    "Notificacion",
    "NotificacionLog",
    "OtrosiArchivo",
    "Pais",
    "ParametroSistema",
    "Persona",
    "PersonaArchivos",
    "PersonaContacto",
    "PersonaContratoHistorico",
    "PersonaEmergencia",
    "PersonaEmpresaHistorico",
    "PersonaIdentidad",
    "Remuneracion",
    "RemuneracionConcepto",
    "Sede",
    "SupervisorEmpresa",
    "TipoContrato",
    "TipoIdentificacion",
    "TipoNovedad",
    "TipoRelacionContractual",
)

_CLASS_MODULES = {
    "Area": ".area",
    "AreaSupervisor": ".area_supervisor",
    "Arl": ".arl",
    "AuditoriaDetalle": ".auditoria_detalle",
    "AuditoriaEvento": ".auditoria_evento",
    "Banco": ".banco",
    "Cargo": ".cargo",
    "Ciudad": ".ciudad",
    "Contrato": ".contrato",
    "ContratoArchivo": ".contrato_archivo",
    "ContratoArlHistorico": ".contrato_arl_historico",
    "ContratoBancoHistorico": ".contrato_banco_historico",
    "ContratoCargoHistorico": ".contrato_cargo_historico",
    "ContratoEpsHistorico": ".contrato_eps_historico",
    "ContratoEstadoHistorico": ".contrato_estado_historico",
    "ContratoFondoCesantiaHistorico": ".contrato_fondo_cesantia_historico",
    "ContratoFondoPensionHistorico": ".contrato_fondo_pension_historico",
    "ContratoNovedad": ".contrato_novedad",
    "ContratoNovedadArchivo": ".contrato_novedad_archivo",
    "ContratoOtrosi": ".contrato_otrosi",
    "ContratoPlantilla": ".contrato_plantilla",
    "ContratoPlantillaVersion": ".contrato_plantilla_version",
    "ContratoSede": ".contrato_sede",
    "ContratoSupervisor": ".contrato_supervisor",
    "CuentaCobro": ".cuenta_cobro",
    "CuentaCobroArchivo": ".cuenta_cobro_archivo",
    "CuentaCobroDetalle": ".cuenta_cobro_detalle",
    "CuentaCobroEstadoHistorico": ".cuenta_cobro_estado_historico",
    "Departamento": ".departamento",
    "Empresa": ".empresa",
    "Eps": ".eps",
    "Estado": ".estado",
    "EstadoCivil": ".estado_civil",
    "Fondo": ".fondo",
    "Genero": ".genero",
    "Horario": ".horario",
    "HorarioBreak": ".horario_break",
    "HorarioDetalle": ".horario_detalle",
    "LogAplicacion": ".log_aplicacion",
    "LogLogin": ".log_login",
    "Notificacion": ".notificacion",
    "NotificacionLog": ".notificacion_log",
    "OtrosiArchivo": ".otrosi_archivo",
    "Pais": ".pais",
    "ParametroSistema": ".parametro_sistema",
    "Persona": ".persona",
    "PersonaArchivos": ".persona_archivos",
    "PersonaContacto": ".persona_contacto",
    "PersonaContratoHistorico": ".persona_contrato_historico",
    "PersonaEmergencia": ".persona_emergencia",
    "PersonaEmpresaHistorico": ".persona_empresa_historico",
    "PersonaIdentidad": ".persona_identidad",
    "Remuneracion": ".remuneracion",
    "RemuneracionConcepto": ".remuneracion_concepto",
    "Sede": ".sede",
    "SupervisorEmpresa": ".supervisor_empresa",
    "TipoContrato": ".tipo_contrato",
    "TipoIdentificacion": ".tipo_identificacion",
    "TipoNovedad": ".tipo_novedad",
    "TipoRelacionContractual": ".tipo_relacion_contractual",
}


def __getattr__(name: str) -> Any:
    module_name = _CLASS_MODULES.get(name)
    if module_name is None:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    value = getattr(import_module(module_name, __name__), name)
    globals()[name] = value
    return value
