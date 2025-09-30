# DSL para Gestión de Urgencias y Traslados en el CRUE - Armenia, Quindío

## 📋 Descripción del Proyecto

Este proyecto implementa un **Lenguaje Específico de Dominio (DSL)** para la gestión de urgencias y traslados en el CRUE (Centro Regulador de Urgencias y Emergencias) de Armenia, Quindío, Colombia. El sistema automatiza la validación de traslados y asignaciones, garantizando que los pacientes reciban la atención adecuada según su estado y que los recursos hospitalarios se utilicen de manera óptima.

## 🎯 Objetivos

- **Automatizar** la validación de traslados y asignaciones del CRUE
- **Garantizar** que los pacientes críticos sean enviados a hospitales con UCI disponible
- **Asegurar** que la ambulancia asignada corresponda a la gravedad del caso
- **Prevenir** la saturación de hospitales de baja complejidad
- **Minimizar** errores en la toma de decisiones en tiempo real
- **Proporcionar** trazabilidad completa de las decisiones

## 📁 Estructura del Proyecto

```
DSL para Gestión de Urgencias y Traslados en el CRUE/
├── README.md                           # Este archivo
├── modelo_conceptual_uml.md            # Parte 1: Modelado Conceptual
├── reglas_ocl_crue.txt                 # Parte 2: Reglas OCL
├── gestion_urgencias_traslados_crue.json # Parte 3: Sintaxis Concreta JSON
├── casos_uso_crue.md                   # Casos de uso prácticos
├── implementacion_dsl_crue.py          # Implementación en Python
└── diagrama_uml_crue.png              # Diagrama UML del sistema
```

## 🚀 Características Principales

### 1. Modelado Conceptual Completo
- **4 clases principales**: Paciente, Hospital, Ambulancia, Traslado
- **3 enumeraciones**: EstadoPaciente, TipoAmbulancia, EstadoTraslado
- **Relaciones bien definidas** con cardinalidades apropiadas
- **Atributos detallados** para cada entidad
- **Métodos de validación** específicos para cada clase

### 2. Reglas OCL Robustas
- **25 reglas OCL** que cubren todos los aspectos del sistema
- **Validación de complejidad** hospitalaria
- **Verificación de disponibilidad** UCI
- **Adecuación de ambulancias** según tipo de paciente
- **Prevención de duplicación** de traslados
- **Validación de integridad** del sistema

### 3. Sintaxis Concreta JSON
- **Estructura JSON completa** con datos reales del CRUE
- **Metadatos del sistema** para trazabilidad
- **Datos de ejemplo** de hospitales, ambulancias, pacientes y traslados
- **Reglas de negocio** codificadas en JSON
- **Estadísticas del sistema** en tiempo real

### 4. Implementación Práctica
- **Sistema completo en Python** con todas las funcionalidades
- **Validación automática** de reglas de negocio
- **Asignación inteligente** de recursos
- **Generación de reportes** y estadísticas
- **Simulación de casos** reales del CRUE

## 🛠️ Instalación y Uso

### Requisitos
- Python 3.7 o superior
- No se requieren dependencias externas

### Instalación
1. Clona o descarga el proyecto
2. Navega al directorio del proyecto
3. Ejecuta el archivo principal:

```bash
python implementacion_dsl_crue.py
```

### Uso del Sistema

#### 1. Cargar Datos
```python
sistema = SistemaCRUE()
sistema.cargar_datos_desde_json('gestion_urgencias_traslados_crue.json')
```

#### 2. Asignar Traslado
```python
exito, mensaje, errores = sistema.asignar_traslado(
    paciente_id="P001",
    motivo="Accidente de tránsito",
    origen="Carrera 70 con Calle 50"
)
```

#### 3. Validar Traslado Existente
```python
traslado = sistema.traslados["T001"]
paciente = sistema.pacientes[traslado.paciente_id]
ambulancia = sistema.ambulancias[traslado.ambulancia_id]
hospital = sistema.hospitales[traslado.hospital_destino_id]

es_valido, errores = traslado.validar_reglas(paciente, ambulancia, hospital)
```

#### 4. Generar Reportes
```python
stats = sistema.generar_reporte_estadisticas()
print(f"Total de traslados: {stats['total_traslados']}")
```

## 📊 Casos de Uso Soportados

### 1. Accidente de Tránsito Múltiple
- **3 heridos** de diferente gravedad
- **Asignación automática** de recursos según prioridad
- **Distribución inteligente** para evitar saturación

### 2. Parto Prematuro en Zona Rural
- **Paciente neonatal** crítico
- **Ambulancia especializada** neonatal
- **Hospital con UCI neonatal** disponible

### 3. Emergencia Masiva - Deslizamiento
- **15 heridos** de diferente gravedad
- **Distribución estratégica** de pacientes
- **Optimización de recursos** hospitalarios

### 4. Paciente con Alergias Conocidas
- **Validación de alergias** en el sistema
- **Verificación de medicamentos** alternativos
- **Asignación segura** de recursos

## 🔍 Validaciones Implementadas

### Reglas de Negocio
1. **Complejidad Hospitalaria**: El hospital debe tener el nivel mínimo requerido
2. **Disponibilidad UCI**: Pacientes críticos requieren UCI disponible
3. **Adecuación de Ambulancia**: El tipo de ambulancia debe ser apropiado
4. **Capacidad Hospitalaria**: No exceder la capacidad máxima
5. **Priorización**: Pacientes críticos tienen máxima prioridad
6. **Tiempo de Respuesta**: Respuesta rápida según prioridad
7. **Distancia Máxima**: Límite razonable de distancia
8. **Equipamiento**: Verificación de equipamiento necesario
9. **Especialidades**: Hospital debe tener especialidades requeridas
10. **Integridad**: Validación de referencias y unicidad

### Métricas de Rendimiento
- **Tiempo de respuesta** por prioridad
- **Tasa de asignación correcta** > 95%
- **Tiempo promedio de traslado** < 25 minutos
- **Reducción de errores** > 80%

## 📈 Beneficios del Sistema

### Para el Personal del CRUE
- ✅ **Reducción de errores** en asignaciones
- ✅ **Automatización** de validaciones
- ✅ **Trazabilidad** completa de decisiones
- ✅ **Interfaz intuitiva** para operadores

### Para los Pacientes
- ✅ **Tiempo de respuesta** más rápido
- ✅ **Asignación correcta** de recursos
- ✅ **Mayor seguridad** en traslados
- ✅ **Mejor atención** médica

### Para el Sistema de Salud
- ✅ **Optimización** de recursos
- ✅ **Reducción de costos** operativos
- ✅ **Mejora en indicadores** de calidad
- ✅ **Escalabilidad** del sistema

## 🔧 Personalización

### Agregar Nuevos Hospitales
```json
{
  "codigo": "H5",
  "nombre": "Nuevo Hospital",
  "nivel": 3,
  "camasUCI": 10,
  "camasUCIDisponibles": 5,
  "activo": true
}
```

### Agregar Nuevas Ambulancias
```json
{
  "id": "AMB005",
  "tipo": "MEDICALIZADA",
  "placa": "XYZ-789",
  "disponible": true,
  "equipamiento": ["Ventilador", "Monitor", "Desfibrilador"]
}
```

### Modificar Reglas de Negocio
```python
sistema.reglas_negocio['tiempo_respuesta'][1] = 3  # 3 minutos para prioridad 1
sistema.reglas_negocio['distancia_maxima'] = 150.0  # 150 km máximo
```

## 📚 Documentación Técnica

### Diagrama UML
El diagrama UML incluye:
- **Clases principales** con atributos y métodos
- **Enumeraciones** para estados y tipos
- **Relaciones** con cardinalidades
- **Invariantes** del sistema

### Reglas OCL
Las reglas OCL cubren:
- **Validación de datos** de entrada
- **Reglas de negocio** específicas
- **Integridad referencial** del sistema
- **Consistencia** de estados

### Sintaxis JSON
El JSON incluye:
- **Estructura completa** del sistema
- **Datos de ejemplo** realistas
- **Metadatos** para trazabilidad
- **Configuración** de reglas

## 🤝 Contribuciones

Para contribuir al proyecto:
1. Fork el repositorio
2. Crea una rama para tu feature
3. Implementa los cambios
4. Agrega tests si es necesario
5. Envía un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

## 👥 Autores

- **Sistema CRUE** - Implementación inicial
- **Equipo de Desarrollo** - Mejoras y funcionalidades adicionales

## 📞 Contacto

Para preguntas o soporte:
- **Email**: soporte@crue.gov.co
- **Teléfono**: +57-6-745-0000
- **Dirección**: CRUE Armenia, Quindío, Colombia

## 🔄 Historial de Versiones

### v1.0.0 (2024-01-15)
- ✅ Implementación inicial del DSL
- ✅ Modelado conceptual completo
- ✅ 25 reglas OCL implementadas
- ✅ Sintaxis JSON funcional
- ✅ Sistema Python operativo
- ✅ Casos de uso documentados

---

**¡Gracias por usar el Sistema CRUE! 🚑**

*Mejorando la atención de emergencias médicas en Colombia*
