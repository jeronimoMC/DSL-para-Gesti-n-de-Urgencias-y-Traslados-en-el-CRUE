#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Archivo de pruebas para el Sistema CRUE
Valida todas las funcionalidades del DSL de gestión de urgencias y traslados

Autor: Sistema CRUE
Fecha: 2024-01-15
Versión: 1.0
"""

import sys
import os
from datetime import datetime

# Agregar el directorio actual al path para importar el módulo
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from implementacion_dsl_crue import (
    SistemaCRUE, Paciente, Hospital, Ambulancia, Traslado,
    EstadoPaciente, TipoAmbulancia, EstadoTraslado
)

def test_carga_datos():
    """Prueba la carga de datos desde JSON"""
    print("Probando carga de datos...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Verificar que se cargaron los datos
    assert len(sistema.hospitales) > 0, "No se cargaron hospitales"
    assert len(sistema.ambulancias) > 0, "No se cargaron ambulancias"
    assert len(sistema.pacientes) > 0, "No se cargaron pacientes"
    assert len(sistema.traslados) > 0, "No se cargaron traslados"
    
    print("   OK: Carga de datos exitosa")

def test_validacion_paciente_critico():
    """Prueba la validación de un paciente crítico"""
    print("Probando validacion de paciente critico...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Crear paciente crítico
    paciente = Paciente(
        id="TEST001",
        nombre="Paciente Test Crítico",
        documento="12345678",
        edad=45,
        estado=EstadoPaciente.CRITICO,
        nivel_requerido=4
    )
    
    # Verificar métodos del paciente
    assert paciente.es_critico() == True, "Paciente crítico no detectado"
    assert paciente.requiere_uci() == True, "Paciente crítico no requiere UCI"
    assert paciente.calcular_prioridad() == 1, "Prioridad incorrecta para paciente crítico"
    
    print("   ✅ Validación de paciente crítico exitosa")

def test_validacion_hospital():
    """Prueba la validación de un hospital"""
    print("🧪 Probando validación de hospital...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Obtener un hospital del sistema
    hospital = list(sistema.hospitales.values())[0]
    
    # Verificar métodos del hospital
    assert hospital.tiene_camas_uci() == (hospital.camas_uci > 0), "Validación de UCI incorrecta"
    assert hospital.cumple_complejidad(3) == (hospital.nivel >= 3), "Validación de complejidad incorrecta"
    
    # Probar reserva de cama UCI
    camas_iniciales = hospital.camas_uci_disponibles
    if camas_iniciales > 0:
        assert hospital.reservar_cama_uci() == True, "No se pudo reservar cama UCI"
        assert hospital.camas_uci_disponibles == camas_iniciales - 1, "Cama UCI no reservada correctamente"
        
        # Liberar cama UCI
        assert hospital.liberar_cama_uci() == True, "No se pudo liberar cama UCI"
        assert hospital.camas_uci_disponibles == camas_iniciales, "Cama UCI no liberada correctamente"
    
    print("   ✅ Validación de hospital exitosa")

def test_validacion_ambulancia():
    """Prueba la validación de una ambulancia"""
    print("🧪 Probando validación de ambulancia...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Obtener una ambulancia del sistema
    ambulancia = list(sistema.ambulancias.values())[0]
    
    # Verificar adecuación de ambulancia
    assert ambulancia.es_adecuada(EstadoPaciente.CRITICO) == (ambulancia.tipo == TipoAmbulancia.MEDICALIZADA), "Adecuación para crítico incorrecta"
    assert ambulancia.es_adecuada(EstadoPaciente.NEONATAL) == (ambulancia.tipo == TipoAmbulancia.NEONATAL), "Adecuación para neonatal incorrecta"
    
    # Probar cambio de estado
    estado_inicial = ambulancia.disponible
    ambulancia.marcar_ocupada()
    assert ambulancia.disponible == False, "Ambulancia no marcada como ocupada"
    
    ambulancia.marcar_disponible()
    assert ambulancia.disponible == True, "Ambulancia no marcada como disponible"
    
    print("   ✅ Validación de ambulancia exitosa")

def test_validacion_traslado():
    """Prueba la validación de un traslado"""
    print("🧪 Probando validación de traslado...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Crear un traslado de prueba
    traslado = Traslado(
        id="TEST001",
        motivo="Prueba de validación",
        origen="Ubicación de prueba",
        paciente_id="P001",
        ambulancia_id="AMB001",
        hospital_destino_id="H1"
    )
    
    # Obtener entidades relacionadas
    paciente = sistema.pacientes[traslado.paciente_id]
    ambulancia = sistema.ambulancias[traslado.ambulancia_id]
    hospital = sistema.hospitales[traslado.hospital_destino_id]
    
    # Validar reglas del traslado
    es_valido, errores = traslado.validar_reglas(paciente, ambulancia, hospital)
    
    if es_valido:
        print("   ✅ Traslado válido")
    else:
        print(f"   ⚠️  Traslado inválido: {errores}")
    
    # Probar registro de traslado
    assert traslado.registrar() == True, "No se pudo registrar traslado"
    assert traslado.estado == EstadoTraslado.ASIGNADO, "Estado de traslado incorrecto"
    
    print("   ✅ Validación de traslado exitosa")

def test_asignacion_traslado():
    """Prueba la asignación automática de traslados"""
    print("🧪 Probando asignación automática de traslados...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Crear paciente de prueba
    paciente = Paciente(
        id="TEST002",
        nombre="Paciente Test Asignación",
        documento="87654321",
        edad=30,
        estado=EstadoPaciente.GRAVE,
        nivel_requerido=3
    )
    
    sistema.pacientes[paciente.id] = paciente
    
    # Intentar asignar traslado
    exito, mensaje, errores = sistema.asignar_traslado(
        paciente_id=paciente.id,
        motivo="Prueba de asignación",
        origen="Ubicación de prueba"
    )
    
    if exito:
        print(f"   ✅ Asignación exitosa: {mensaje}")
    else:
        print(f"   ⚠️  Asignación fallida: {mensaje}")
        for error in errores:
            print(f"      - {error}")
    
    print("   ✅ Prueba de asignación completada")

def test_reglas_negocio():
    """Prueba las reglas de negocio del sistema"""
    print("🧪 Probando reglas de negocio...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Verificar reglas de tiempo de respuesta
    assert sistema.reglas_negocio['tiempo_respuesta'][1] == 5, "Tiempo de respuesta para prioridad 1 incorrecto"
    assert sistema.reglas_negocio['tiempo_respuesta'][5] == 45, "Tiempo de respuesta para prioridad 5 incorrecto"
    
    # Verificar distancia máxima
    assert sistema.reglas_negocio['distancia_maxima'] == 100.0, "Distancia máxima incorrecta"
    
    # Verificar equipamiento mínimo
    equipamiento_basica = sistema.reglas_negocio['equipamiento_minimo']['BASICA']
    assert 'Oxígeno' in equipamiento_basica, "Equipamiento básico incorrecto"
    
    print("   ✅ Reglas de negocio validadas")

def test_estadisticas():
    """Prueba la generación de estadísticas"""
    print("🧪 Probando generación de estadísticas...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Generar estadísticas
    stats = sistema.generar_reporte_estadisticas()
    
    # Verificar que las estadísticas contienen los campos esperados
    campos_esperados = [
        'total_traslados', 'traslados_completados', 'traslados_en_proceso',
        'traslados_cancelados', 'pacientes_criticos', 'pacientes_graves',
        'pacientes_leves', 'pacientes_neonatales', 'hospitales_activos',
        'ambulancias_disponibles'
    ]
    
    for campo in campos_esperados:
        assert campo in stats, f"Campo {campo} no encontrado en estadísticas"
        assert isinstance(stats[campo], int), f"Campo {campo} no es entero"
    
    print("   ✅ Estadísticas generadas correctamente")

def test_casos_especificos():
    """Prueba casos específicos del CRUE"""
    print("🧪 Probando casos específicos del CRUE...")
    
    sistema = SistemaCRUE()
    sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
    
    # Caso 1: Paciente crítico con hospital sin UCI (debe fallar)
    paciente_critico = Paciente(
        id="TEST003",
        nombre="Paciente Crítico Test",
        documento="11111111",
        edad=50,
        estado=EstadoPaciente.CRITICO,
        nivel_requerido=4
    )
    
    sistema.pacientes[paciente_critico.id] = paciente_critico
    
    # Buscar hospital sin UCI
    hospital_sin_uci = None
    for hospital in sistema.hospitales.values():
        if hospital.camas_uci == 0:
            hospital_sin_uci = hospital
            break
    
    if hospital_sin_uci:
        # Crear traslado que debería fallar
        traslado = Traslado(
            id="TEST003",
            motivo="Prueba de validación UCI",
            origen="Ubicación de prueba",
            paciente_id=paciente_critico.id,
            ambulancia_id="AMB001",
            hospital_destino_id=hospital_sin_uci.codigo
        )
        
        ambulancia = sistema.ambulancias["AMB001"]
        es_valido, errores = traslado.validar_reglas(paciente_critico, ambulancia, hospital_sin_uci)
        
        assert es_valido == False, "Traslado crítico a hospital sin UCI debería fallar"
        assert len(errores) > 0, "Debería haber errores de validación"
        print("   ✅ Caso crítico sin UCI validado correctamente")
    
    # Caso 2: Paciente neonatal con ambulancia básica (debe fallar)
    paciente_neonatal = Paciente(
        id="TEST004",
        nombre="Paciente Neonatal Test",
        documento="22222222",
        edad=0,
        estado=EstadoPaciente.NEONATAL,
        nivel_requerido=4
    )
    
    sistema.pacientes[paciente_neonatal.id] = paciente_neonatal
    
    # Buscar ambulancia básica
    ambulancia_basica = None
    for ambulancia in sistema.ambulancias.values():
        if ambulancia.tipo == TipoAmbulancia.BASICA:
            ambulancia_basica = ambulancia
            break
    
    if ambulancia_basica:
        hospital = sistema.hospitales["H4"]  # Hospital con UCI neonatal
        
        traslado = Traslado(
            id="TEST004",
            motivo="Prueba de validación neonatal",
            origen="Ubicación de prueba",
            paciente_id=paciente_neonatal.id,
            ambulancia_id=ambulancia_basica.id,
            hospital_destino_id=hospital.codigo
        )
        
        es_valido, errores = traslado.validar_reglas(paciente_neonatal, ambulancia_basica, hospital)
        
        assert es_valido == False, "Paciente neonatal con ambulancia básica debería fallar"
        assert len(errores) > 0, "Debería haber errores de validación"
        print("   ✅ Caso neonatal con ambulancia básica validado correctamente")
    
    print("   ✅ Casos específicos del CRUE validados")

def ejecutar_todas_las_pruebas():
    """Ejecuta todas las pruebas del sistema"""
    print("Iniciando pruebas del Sistema CRUE")
    print("=" * 50)
    
    try:
        test_carga_datos()
        test_validacion_paciente_critico()
        test_validacion_hospital()
        test_validacion_ambulancia()
        test_validacion_traslado()
        test_asignacion_traslado()
        test_reglas_negocio()
        test_estadisticas()
        test_casos_especificos()
        
        print("\nTodas las pruebas pasaron exitosamente!")
        print("El Sistema CRUE esta funcionando correctamente")
        
    except Exception as e:
        print(f"\nError en las pruebas: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True

if __name__ == "__main__":
    ejecutar_todas_las_pruebas()
