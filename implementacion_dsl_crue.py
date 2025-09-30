#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Implementación práctica del DSL para Gestión de Urgencias y Traslados en el CRUE
Sistema de validación y gestión de traslados de emergencia

Autor: Sistema CRUE
Fecha: 2024-01-15
Versión: 1.0
"""

import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from enum import Enum
import math

class EstadoPaciente(Enum):
    """Estados posibles de un paciente"""
    LEVE = "LEVE"
    GRAVE = "GRAVE"
    CRITICO = "CRITICO"
    NEONATAL = "NEONATAL"

class TipoAmbulancia(Enum):
    """Tipos de ambulancias disponibles"""
    BASICA = "BASICA"
    MEDICALIZADA = "MEDICALIZADA"
    NEONATAL = "NEONATAL"

class EstadoTraslado(Enum):
    """Estados posibles de un traslado"""
    SOLICITADO = "SOLICITADO"
    ASIGNADO = "ASIGNADO"
    EN_CAMINO = "EN_CAMINO"
    EN_TRASLADO = "EN_TRASLADO"
    COMPLETADO = "COMPLETADO"
    CANCELADO = "CANCELADO"

class Paciente:
    """Clase que representa un paciente en el sistema CRUE"""
    
    def __init__(self, id: str, nombre: str, documento: str, edad: int, 
                 estado: EstadoPaciente, nivel_requerido: int, **kwargs):
        self.id = id
        self.nombre = nombre
        self.documento = documento
        self.edad = edad
        self.estado = estado
        self.nivel_requerido = nivel_requerido
        self.fecha_nacimiento = kwargs.get('fecha_nacimiento')
        self.telefono_contacto = kwargs.get('telefono_contacto')
        self.direccion = kwargs.get('direccion')
        self.alergias = kwargs.get('alergias', [])
        self.diagnostico = kwargs.get('diagnostico')
        self.prioridad = kwargs.get('prioridad', 5)
    
    def es_critico(self) -> bool:
        """Verifica si el paciente está en estado crítico"""
        return self.estado == EstadoPaciente.CRITICO
    
    def requiere_uci(self) -> bool:
        """Verifica si el paciente requiere UCI"""
        return self.estado in [EstadoPaciente.CRITICO, EstadoPaciente.NEONATAL]
    
    def es_neonatal(self) -> bool:
        """Verifica si es un paciente neonatal"""
        return self.estado == EstadoPaciente.NEONATAL
    
    def calcular_prioridad(self) -> int:
        """Calcula la prioridad del paciente (1-5)"""
        if self.estado == EstadoPaciente.CRITICO:
            return 1
        elif self.estado == EstadoPaciente.NEONATAL:
            return 1
        elif self.estado == EstadoPaciente.GRAVE:
            return 2
        else:
            return 4

class Hospital:
    """Clase que representa un hospital en el sistema CRUE"""
    
    def __init__(self, codigo: str, nombre: str, nivel: int, 
                 camas_uci: int, camas_uci_disponibles: int, **kwargs):
        self.codigo = codigo
        self.nombre = nombre
        self.nivel = nivel
        self.camas_uci = camas_uci
        self.camas_uci_disponibles = camas_uci_disponibles
        self.camas_urgencias = kwargs.get('camas_urgencias', 0)
        self.camas_urgencias_disponibles = kwargs.get('camas_urgencias_disponibles', 0)
        self.direccion = kwargs.get('direccion')
        self.telefono = kwargs.get('telefono')
        self.especialidades = kwargs.get('especialidades', [])
        self.activo = kwargs.get('activo', True)
        self.coordenadas = kwargs.get('coordenadas', {})
    
    def tiene_camas_uci(self) -> bool:
        """Verifica si el hospital tiene camas UCI"""
        return self.camas_uci > 0
    
    def reservar_cama_uci(self) -> bool:
        """Reserva una cama UCI si está disponible"""
        if self.camas_uci_disponibles > 0:
            self.camas_uci_disponibles -= 1
            return True
        return False
    
    def liberar_cama_uci(self) -> bool:
        """Libera una cama UCI"""
        if self.camas_uci_disponibles < self.camas_uci:
            self.camas_uci_disponibles += 1
            return True
        return False
    
    def cumple_complejidad(self, nivel_req: int) -> bool:
        """Verifica si el hospital cumple con el nivel de complejidad requerido"""
        return self.nivel >= nivel_req
    
    def tiene_capacidad(self) -> bool:
        """Verifica si el hospital tiene capacidad disponible"""
        return (self.camas_uci_disponibles > 0 or 
                self.camas_urgencias_disponibles > 0)
    
    def calcular_distancia(self, origen: Dict[str, float]) -> float:
        """Calcula la distancia desde un punto de origen (simplificado)"""
        if not self.coordenadas or not origen:
            return 0.0
        
        # Fórmula simplificada de distancia euclidiana
        lat_diff = self.coordenadas.get('latitud', 0) - origen.get('latitud', 0)
        lon_diff = self.coordenadas.get('longitud', 0) - origen.get('longitud', 0)
        return math.sqrt(lat_diff**2 + lon_diff**2) * 111  # Aproximación a km

class Ambulancia:
    """Clase que representa una ambulancia en el sistema CRUE"""
    
    def __init__(self, id: str, tipo: TipoAmbulancia, placa: str, 
                 disponible: bool, **kwargs):
        self.id = id
        self.tipo = tipo
        self.placa = placa
        self.disponible = disponible
        self.conductor = kwargs.get('conductor')
        self.medico = kwargs.get('medico')
        self.enfermero = kwargs.get('enfermero')
        self.equipamiento = kwargs.get('equipamiento', [])
        self.ubicacion_actual = kwargs.get('ubicacion_actual')
        self.kilometraje = kwargs.get('kilometraje', 0)
        self.fecha_ultimo_mantenimiento = kwargs.get('fecha_ultimo_mantenimiento')
        self.coordenadas = kwargs.get('coordenadas', {})
    
    def es_adecuada(self, estado_paciente: EstadoPaciente) -> bool:
        """Verifica si la ambulancia es adecuada para el estado del paciente"""
        if estado_paciente == EstadoPaciente.CRITICO:
            return self.tipo == TipoAmbulancia.MEDICALIZADA
        elif estado_paciente == EstadoPaciente.NEONATAL:
            return self.tipo == TipoAmbulancia.NEONATAL
        elif estado_paciente == EstadoPaciente.GRAVE:
            return self.tipo in [TipoAmbulancia.MEDICALIZADA, TipoAmbulancia.BASICA]
        else:  # LEVE
            return self.tipo in [TipoAmbulancia.BASICA, TipoAmbulancia.MEDICALIZADA]
    
    def marcar_disponible(self):
        """Marca la ambulancia como disponible"""
        self.disponible = True
    
    def marcar_ocupada(self):
        """Marca la ambulancia como ocupada"""
        self.disponible = False
    
    def tiene_equipamiento(self, equipamiento: str) -> bool:
        """Verifica si la ambulancia tiene un equipamiento específico"""
        return equipamiento in self.equipamiento
    
    def calcular_tiempo_estimado(self, destino: Dict[str, float]) -> int:
        """Calcula el tiempo estimado de llegada al destino (en minutos)"""
        if not self.coordenadas or not destino:
            return 30  # Tiempo por defecto
        
        distancia = self.calcular_distancia(destino)
        # Velocidad promedio de 60 km/h en ciudad
        return int((distancia / 60) * 60)

class Traslado:
    """Clase que representa un traslado en el sistema CRUE"""
    
    def __init__(self, id: str, motivo: str, origen: str, 
                 paciente_id: str, ambulancia_id: str, hospital_destino_id: str, **kwargs):
        self.id = id
        self.motivo = motivo
        self.origen = origen
        self.fecha_solicitud = kwargs.get('fecha_solicitud', datetime.now())
        self.fecha_asignacion = kwargs.get('fecha_asignacion')
        self.fecha_inicio = kwargs.get('fecha_inicio')
        self.fecha_fin = kwargs.get('fecha_fin')
        self.estado = EstadoTraslado.SOLICITADO
        self.prioridad = kwargs.get('prioridad', 5)
        self.observaciones = kwargs.get('observaciones', '')
        self.paciente_id = paciente_id
        self.ambulancia_id = ambulancia_id
        self.hospital_destino_id = hospital_destino_id
        self.distancia = kwargs.get('distancia', 0.0)
        self.tiempo_estimado = kwargs.get('tiempo_estimado', 30)
        self.coordenadas_origen = kwargs.get('coordenadas_origen', {})
        self.coordenadas_destino = kwargs.get('coordenadas_destino', {})
    
    def validar_reglas(self, paciente: Paciente, ambulancia: Ambulancia, 
                      hospital: Hospital) -> Tuple[bool, List[str]]:
        """Valida las reglas de negocio del traslado"""
        errores = []
        
        # Regla 1: Validación de complejidad hospitalaria
        if not hospital.cumple_complejidad(paciente.nivel_requerido):
            errores.append(f"Hospital nivel {hospital.nivel} no puede atender paciente que requiere nivel {paciente.nivel_requerido}")
        
        # Regla 2: Validación de disponibilidad UCI para pacientes críticos
        if paciente.requiere_uci() and hospital.camas_uci_disponibles <= 0:
            errores.append(f"Paciente {paciente.estado.value} requiere UCI pero hospital no tiene camas disponibles")
        
        # Regla 3: Validación de adecuación de ambulancia
        if not ambulancia.es_adecuada(paciente.estado):
            errores.append(f"Ambulancia {ambulancia.tipo.value} no es adecuada para paciente {paciente.estado.value}")
        
        # Regla 4: Validación de disponibilidad de ambulancia
        if not ambulancia.disponible:
            errores.append(f"Ambulancia {ambulancia.id} no está disponible")
        
        # Regla 5: Validación de estado del hospital
        if not hospital.activo:
            errores.append(f"Hospital {hospital.codigo} no está activo")
        
        # Regla 6: Validación de distancia máxima
        if self.distancia > 100.0:
            errores.append(f"Distancia del traslado ({self.distancia} km) excede el límite máximo")
        
        # Regla 7: Validación de equipamiento para pacientes críticos
        if paciente.es_critico():
            equipamiento_requerido = ['Ventilador', 'Monitor']
            for equip in equipamiento_requerido:
                if not ambulancia.tiene_equipamiento(equip):
                    errores.append(f"Ambulancia no tiene equipamiento requerido: {equip}")
        
        # Regla 8: Validación de especialidades para pacientes neonatales
        if paciente.es_neonatal() and 'Neonatología' not in hospital.especialidades:
            errores.append(f"Hospital no tiene especialidad en Neonatología requerida para paciente neonatal")
        
        return len(errores) == 0, errores
    
    def registrar(self) -> bool:
        """Registra el traslado en el sistema"""
        if self.estado == EstadoTraslado.SOLICITADO:
            self.estado = EstadoTraslado.ASIGNADO
            self.fecha_asignacion = datetime.now()
            return True
        return False
    
    def cancelar(self, razon: str):
        """Cancela el traslado con una razón"""
        self.estado = EstadoTraslado.CANCELADO
        self.observaciones += f" | Cancelado: {razon}"
    
    def completar(self):
        """Marca el traslado como completado"""
        self.estado = EstadoTraslado.COMPLETADO
        self.fecha_fin = datetime.now()
    
    def calcular_tiempo_total(self) -> int:
        """Calcula el tiempo total del traslado en minutos"""
        if self.fecha_fin and self.fecha_solicitud:
            return int((self.fecha_fin - self.fecha_solicitud).total_seconds() / 60)
        return 0

class SistemaCRUE:
    """Sistema principal de gestión de urgencias y traslados del CRUE"""
    
    def __init__(self):
        self.pacientes: Dict[str, Paciente] = {}
        self.hospitales: Dict[str, Hospital] = {}
        self.ambulancias: Dict[str, Ambulancia] = {}
        self.traslados: Dict[str, Traslado] = {}
        self.reglas_negocio = {
            'tiempo_respuesta': {
                1: 5, 2: 15, 3: 20, 4: 30, 5: 45
            },
            'distancia_maxima': 100.0,
            'equipamiento_minimo': {
                'BASICA': ['Oxígeno', 'Botiquín Básico', 'Camilla'],
                'MEDICALIZADA': ['Ventilador', 'Monitor', 'Desfibrilador', 'Oxígeno'],
                'NEONATAL': ['Incubadora', 'Ventilador Neonatal', 'Monitor Neonatal']
            }
        }
    
    def cargar_datos_desde_json(self, archivo_json: str):
        """Carga los datos del sistema desde un archivo JSON"""
        try:
            with open(archivo_json, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            # Cargar hospitales
            for h_data in datos.get('hospitales', []):
                hospital = Hospital(**h_data)
                self.hospitales[hospital.codigo] = hospital
            
            # Cargar ambulancias
            for a_data in datos.get('ambulancias', []):
                a_data['tipo'] = TipoAmbulancia(a_data['tipo'])
                ambulancia = Ambulancia(**a_data)
                self.ambulancias[ambulancia.id] = ambulancia
            
            # Cargar pacientes
            for p_data in datos.get('pacientes', []):
                p_data['estado'] = EstadoPaciente(p_data['estado'])
                paciente = Paciente(**p_data)
                self.pacientes[paciente.id] = paciente
            
            # Cargar traslados
            for t_data in datos.get('traslados', []):
                t_data['estado'] = EstadoTraslado(t_data['estado'])
                if t_data.get('fecha_solicitud'):
                    t_data['fecha_solicitud'] = datetime.fromisoformat(t_data['fecha_solicitud'].replace('Z', '+00:00'))
                if t_data.get('fecha_asignacion'):
                    t_data['fecha_asignacion'] = datetime.fromisoformat(t_data['fecha_asignacion'].replace('Z', '+00:00'))
                if t_data.get('fecha_inicio'):
                    t_data['fecha_inicio'] = datetime.fromisoformat(t_data['fecha_inicio'].replace('Z', '+00:00'))
                if t_data.get('fecha_fin'):
                    t_data['fecha_fin'] = datetime.fromisoformat(t_data['fecha_fin'].replace('Z', '+00:00'))
                
                traslado = Traslado(**t_data)
                self.traslados[traslado.id] = traslado
            
            print(f"Datos cargados exitosamente:")
            print(f"   - {len(self.hospitales)} hospitales")
            print(f"   - {len(self.ambulancias)} ambulancias")
            print(f"   - {len(self.pacientes)} pacientes")
            print(f"   - {len(self.traslados)} traslados")
            
        except Exception as e:
            print(f"Error al cargar datos: {e}")
    
    def buscar_ambulancia_adecuada(self, estado_paciente: EstadoPaciente) -> Optional[Ambulancia]:
        """Busca una ambulancia adecuada para el estado del paciente"""
        for ambulancia in self.ambulancias.values():
            if ambulancia.disponible and ambulancia.es_adecuada(estado_paciente):
                return ambulancia
        return None
    
    def buscar_hospital_adecuado(self, nivel_requerido: int, requiere_uci: bool = False) -> Optional[Hospital]:
        """Busca un hospital adecuado para el nivel requerido y disponibilidad UCI"""
        for hospital in self.hospitales.values():
            if (hospital.activo and 
                hospital.cumple_complejidad(nivel_requerido) and
                (not requiere_uci or hospital.camas_uci_disponibles > 0)):
                return hospital
        return None
    
    def asignar_traslado(self, paciente_id: str, motivo: str, origen: str) -> Tuple[bool, str, List[str]]:
        """Asigna un traslado para un paciente"""
        if paciente_id not in self.pacientes:
            return False, "Paciente no encontrado", []
        
        paciente = self.pacientes[paciente_id]
        
        # Buscar ambulancia adecuada
        ambulancia = self.buscar_ambulancia_adecuada(paciente.estado)
        if not ambulancia:
            return False, "No hay ambulancias disponibles adecuadas", []
        
        # Buscar hospital adecuado
        hospital = self.buscar_hospital_adecuado(
            paciente.nivel_requerido, 
            paciente.requiere_uci()
        )
        if not hospital:
            return False, "No hay hospitales disponibles adecuados", []
        
        # Crear traslado
        traslado_id = f"T{len(self.traslados) + 1:03d}"
        traslado = Traslado(
            id=traslado_id,
            motivo=motivo,
            origen=origen,
            paciente_id=paciente_id,
            ambulancia_id=ambulancia.id,
            hospital_destino_id=hospital.codigo,
            prioridad=paciente.calcular_prioridad()
        )
        
        # Validar reglas
        es_valido, errores = traslado.validar_reglas(paciente, ambulancia, hospital)
        
        if es_valido:
            # Registrar traslado
            traslado.registrar()
            self.traslados[traslado_id] = traslado
            
            # Marcar ambulancia como ocupada
            ambulancia.marcar_ocupada()
            
            # Reservar cama UCI si es necesario
            if paciente.requiere_uci():
                hospital.reservar_cama_uci()
            
            return True, f"Traslado {traslado_id} asignado exitosamente", []
        else:
            return False, "Error en validación de reglas", errores
    
    def generar_reporte_estadisticas(self) -> Dict:
        """Genera un reporte de estadísticas del sistema"""
        total_traslados = len(self.traslados)
        traslados_completados = len([t for t in self.traslados.values() if t.estado == EstadoTraslado.COMPLETADO])
        traslados_en_proceso = len([t for t in self.traslados.values() if t.estado in [EstadoTraslado.ASIGNADO, EstadoTraslado.EN_CAMINO, EstadoTraslado.EN_TRASLADO]])
        traslados_cancelados = len([t for t in self.traslados.values() if t.estado == EstadoTraslado.CANCELADO])
        
        # Contar pacientes por estado
        pacientes_criticos = len([p for p in self.pacientes.values() if p.es_critico()])
        pacientes_graves = len([p for p in self.pacientes.values() if p.estado == EstadoPaciente.GRAVE])
        pacientes_leves = len([p for p in self.pacientes.values() if p.estado == EstadoPaciente.LEVE])
        pacientes_neonatales = len([p for p in self.pacientes.values() if p.es_neonatal()])
        
        return {
            'total_traslados': total_traslados,
            'traslados_completados': traslados_completados,
            'traslados_en_proceso': traslados_en_proceso,
            'traslados_cancelados': traslados_cancelados,
            'pacientes_criticos': pacientes_criticos,
            'pacientes_graves': pacientes_graves,
            'pacientes_leves': pacientes_leves,
            'pacientes_neonatales': pacientes_neonatales,
            'hospitales_activos': len([h for h in self.hospitales.values() if h.activo]),
            'ambulancias_disponibles': len([a for a in self.ambulancias.values() if a.disponible])
        }

def main():
    """Función principal para demostrar el uso del sistema"""
    print("Sistema CRUE - Gestion de Urgencias y Traslados")
    print("=" * 50)
    
    # Crear instancia del sistema
    sistema = SistemaCRUE()
    
    # Cargar datos desde JSON
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    print("\nReporte de Estadisticas:")
    print("-" * 30)
    stats = sistema.generar_reporte_estadisticas()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print("\nValidacion de Traslados Existentes:")
    print("-" * 40)
    for traslado in sistema.traslados.values():
        paciente = sistema.pacientes[traslado.paciente_id]
        ambulancia = sistema.ambulancias[traslado.ambulancia_id]
        hospital = sistema.hospitales[traslado.hospital_destino_id]
        
        es_valido, errores = traslado.validar_reglas(paciente, ambulancia, hospital)
        estado_icono = "OK" if es_valido else "ERROR"
        print(f"   {estado_icono} Traslado {traslado.id}: {paciente.nombre} -> {hospital.nombre}")
        if errores:
            for error in errores:
                print(f"      WARNING: {error}")
    
    print("\nSimulacion de Nuevo Traslado:")
    print("-" * 35)
    
    # Simular nuevo traslado
    nuevo_paciente = Paciente(
        id="P005",
        nombre="Juan Perez",
        documento="99887766",
        edad=35,
        estado=EstadoPaciente.CRITICO,
        nivel_requerido=4,
        diagnostico="Accidente de transito"
    )
    
    sistema.pacientes[nuevo_paciente.id] = nuevo_paciente
    
    exito, mensaje, errores = sistema.asignar_traslado(
        paciente_id="P005",
        motivo="Accidente de transito",
        origen="Carrera 14 con Calle 20"
    )
    
    if exito:
        print(f"   OK: {mensaje}")
    else:
        print(f"   ERROR: {mensaje}")
        for error in errores:
            print(f"      WARNING: {error}")
    
    print("\nEstadisticas Finales:")
    print("-" * 25)
    stats_final = sistema.generar_reporte_estadisticas()
    for key, value in stats_final.items():
        print(f"   {key}: {value}")

if __name__ == "__main__":
    main()
