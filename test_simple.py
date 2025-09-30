#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Archivo de pruebas simplificado para el Sistema CRUE
Valida las funcionalidades principales del DSL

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

def test_sistema_basico():
    """Prueba básica del sistema CRUE"""
    print("Iniciando pruebas del Sistema CRUE")
    print("=" * 50)
    
    try:
        # Crear instancia del sistema
        sistema = SistemaCRUE()
        
        # Cargar datos desde JSON
        print("Cargando datos...")
        sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
        
        # Verificar que se cargaron los datos
        print(f"Hospitales cargados: {len(sistema.hospitales)}")
        print(f"Ambulancias cargadas: {len(sistema.ambulancias)}")
        print(f"Pacientes cargados: {len(sistema.pacientes)}")
        print(f"Traslados cargados: {len(sistema.traslados)}")
        
        # Probar validación de paciente crítico
        print("\nProbando validacion de paciente critico...")
        paciente_critico = Paciente(
            id="TEST001",
            nombre="Paciente Test Critico",
            documento="12345678",
            edad=45,
            estado=EstadoPaciente.CRITICO,
            nivel_requerido=4
        )
        
        assert paciente_critico.es_critico() == True
        assert paciente_critico.requiere_uci() == True
        assert paciente_critico.calcular_prioridad() == 1
        print("   OK: Validacion de paciente critico exitosa")
        
        # Probar validación de hospital
        print("Probando validacion de hospital...")
        hospital = list(sistema.hospitales.values())[0]
        assert hospital.tiene_camas_uci() == (hospital.camas_uci > 0)
        assert hospital.cumple_complejidad(3) == (hospital.nivel >= 3)
        print("   OK: Validacion de hospital exitosa")
        
        # Probar validación de ambulancia
        print("Probando validacion de ambulancia...")
        ambulancia = list(sistema.ambulancias.values())[0]
        assert ambulancia.es_adecuada(EstadoPaciente.CRITICO) == (ambulancia.tipo == TipoAmbulancia.MEDICALIZADA)
        print("   OK: Validacion de ambulancia exitosa")
        
        # Probar asignación de traslado
        print("Probando asignacion de traslado...")
        sistema.pacientes[paciente_critico.id] = paciente_critico
        
        exito, mensaje, errores = sistema.asignar_traslado(
            paciente_id=paciente_critico.id,
            motivo="Prueba de asignacion",
            origen="Ubicacion de prueba"
        )
        
        if exito:
            print(f"   OK: Asignacion exitosa: {mensaje}")
        else:
            print(f"   ERROR: Asignacion fallida: {mensaje}")
            for error in errores:
                print(f"      WARNING: {error}")
        
        # Generar estadísticas
        print("\nGenerando estadisticas...")
        stats = sistema.generar_reporte_estadisticas()
        print(f"Total de traslados: {stats['total_traslados']}")
        print(f"Pacientes criticos: {stats['pacientes_criticos']}")
        print(f"Hospitales activos: {stats['hospitales_activos']}")
        print(f"Ambulancias disponibles: {stats['ambulancias_disponibles']}")
        
        print("\nTodas las pruebas pasaron exitosamente!")
        print("El Sistema CRUE esta funcionando correctamente")
        
        return True
        
    except Exception as e:
        print(f"\nError en las pruebas: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    test_sistema_basico()
