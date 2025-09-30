# Parte 1: Modelado Conceptual - DSL para Gestión de Urgencias y Traslados en el CRUE

## Diagrama UML Mejorado

### Clases Principales

#### 1. Paciente
**Propósito:** Representa un paciente que requiere traslado de emergencia
**Atributos:**
- `id: String` (PK) - Identificador único del paciente
- `nombre: String` - Nombre completo del paciente
- `documento: String` - Número de documento de identidad
- `edad: Integer` - Edad del paciente
- `estado: EstadoPaciente` - Estado médico actual (leve, grave, crítico, neonatal)
- `nivelRequerido: Integer` - Nivel mínimo de complejidad hospitalaria requerida
- `fechaNacimiento: Date` - Fecha de nacimiento para validaciones
- `telefonoContacto: String` - Teléfono de contacto de emergencia
- `direccion: String` - Dirección del paciente
- `alergias: String` - Alergias conocidas del paciente

**Métodos:**
- `getId(): String` - Obtener ID del paciente
- `setId(String id): void` - Establecer ID del paciente
- `getNombre(): String` - Obtener nombre del paciente
- `setNombre(String nombre): void` - Establecer nombre del paciente
- `getDocumento(): String` - Obtener documento del paciente
- `setDocumento(String documento): void` - Establecer documento del paciente
- `getEdad(): Integer` - Obtener edad del paciente
- `setEdad(Integer edad): void` - Establecer edad del paciente
- `getEstado(): EstadoPaciente` - Obtener estado del paciente
- `setEstado(EstadoPaciente estado): void` - Establecer estado del paciente
- `getNivelRequerido(): Integer` - Obtener nivel requerido
- `setNivelRequerido(Integer nivel): void` - Establecer nivel requerido
- `esCritico(): Boolean` - Verificar si el paciente está en estado crítico
- `requiereUCI(): Boolean` - Verificar si el paciente requiere UCI
- `esNeonatal(): Boolean` - Verificar si es un paciente neonatal
- `calcularPrioridad(): Integer` - Calcular prioridad de traslado (1-5)

#### 2. Hospital
**Propósito:** Representa un centro hospitalario receptor de traslados
**Atributos:**
- `codigo: String` (PK) - Código único del hospital
- `nombre: String` - Nombre del hospital
- `nivel: Integer` - Nivel de complejidad (1-4)
- `camasUCI: Integer` - Total de camas UCI
- `camasUCIDisponibles: Integer` - Camas UCI disponibles
- `camasUrgencias: Integer` - Total de camas de urgencias
- `camasUrgenciasDisponibles: Integer` - Camas de urgencias disponibles
- `direccion: String` - Dirección del hospital
- `telefono: String` - Teléfono de contacto
- `especialidades: String[]` - Especialidades médicas disponibles
- `activo: Boolean` - Indica si el hospital está operativo

**Métodos:**
- `getCodigo(): String` - Obtener código del hospital
- `setCodigo(String codigo): void` - Establecer código del hospital
- `getNombre(): String` - Obtener nombre del hospital
- `setNombre(String nombre): void` - Establecer nombre del hospital
- `getNivel(): Integer` - Obtener nivel de complejidad
- `setNivel(Integer nivel): void` - Establecer nivel de complejidad
- `getCamasUCI(): Integer` - Obtener total de camas UCI
- `setCamasUCI(Integer camas): void` - Establecer total de camas UCI
- `getCamasUCIDisponibles(): Integer` - Obtener camas UCI disponibles
- `setCamasUCIDisponibles(Integer camas): void` - Establecer camas UCI disponibles
- `tieneCamasUCI(): Boolean` - Verificar si tiene camas UCI
- `reservarCamaUCI(): Boolean` - Reservar una cama UCI
- `liberarCamaUCI(): Boolean` - Liberar una cama UCI
- `cumpleComplejidad(Integer nivelReq): Boolean` - Verificar si cumple nivel requerido
- `tieneCapacidad(): Boolean` - Verificar si tiene capacidad disponible
- `calcularDistancia(String origen): Double` - Calcular distancia desde origen

#### 3. Ambulancia
**Propósito:** Representa una unidad de ambulancia para traslados
**Atributos:**
- `id: String` (PK) - Identificador único de la ambulancia
- `tipo: TipoAmbulancia` - Tipo de ambulancia (básica, medicalizada, neonatal)
- `placa: String` - Placa del vehículo
- `disponible: Boolean` - Estado de disponibilidad
- `conductor: String` - Nombre del conductor
- `medico: String` - Nombre del médico asignado
- `enfermero: String` - Nombre del enfermero asignado
- `equipamiento: String[]` - Equipamiento médico disponible
- `ubicacionActual: String` - Ubicación actual de la ambulancia
- `kilometraje: Integer` - Kilometraje del vehículo
- `fechaUltimoMantenimiento: Date` - Fecha del último mantenimiento

**Métodos:**
- `getId(): String` - Obtener ID de la ambulancia
- `setId(String id): void` - Establecer ID de la ambulancia
- `getTipo(): TipoAmbulancia` - Obtener tipo de ambulancia
- `setTipo(TipoAmbulancia tipo): void` - Establecer tipo de ambulancia
- `getPlaca(): String` - Obtener placa de la ambulancia
- `setPlaca(String placa): void` - Establecer placa de la ambulancia
- `isDisponible(): Boolean` - Verificar disponibilidad
- `setDisponible(Boolean disponible): void` - Establecer disponibilidad
- `esAdecuada(EstadoPaciente estado): Boolean` - Verificar si es adecuada para el estado del paciente
- `marcarDisponible(): void` - Marcar como disponible
- `marcarOcupada(): void` - Marcar como ocupada
- `tieneEquipamiento(String equipamiento): Boolean` - Verificar equipamiento específico
- `calcularTiempoEstimado(String destino): Integer` - Calcular tiempo estimado de llegada

#### 4. Traslado
**Propósito:** Representa un evento de traslado de paciente
**Atributos:**
- `id: String` (PK) - Identificador único del traslado
- `motivo: String` - Motivo del traslado
- `origen: String` - Lugar de origen del traslado
- `fechaSolicitud: DateTime` - Fecha y hora de solicitud
- `fechaAsignacion: DateTime` - Fecha y hora de asignación
- `fechaInicio: DateTime` - Fecha y hora de inicio del traslado
- `fechaFin: DateTime` - Fecha y hora de finalización
- `estado: EstadoTraslado` - Estado actual del traslado
- `prioridad: Integer` - Prioridad del traslado (1-5)
- `observaciones: String` - Observaciones adicionales
- `pacienteId: String` (FK) - Referencia al paciente
- `ambulanciaId: String` (FK) - Referencia a la ambulancia
- `hospitalDestinoId: String` (FK) - Referencia al hospital destino
- `distancia: Double` - Distancia del traslado en km
- `tiempoEstimado: Integer` - Tiempo estimado en minutos

**Métodos:**
- `getId(): String` - Obtener ID del traslado
- `setId(String id): void` - Establecer ID del traslado
- `getMotivo(): String` - Obtener motivo del traslado
- `setMotivo(String motivo): void` - Establecer motivo del traslado
- `getOrigen(): String` - Obtener origen del traslado
- `setOrigen(String origen): void` - Establecer origen del traslado
- `getFechaSolicitud(): DateTime` - Obtener fecha de solicitud
- `setFechaSolicitud(DateTime fecha): void` - Establecer fecha de solicitud
- `getFechaAsignacion(): DateTime` - Obtener fecha de asignación
- `setFechaAsignacion(DateTime fecha): void` - Establecer fecha de asignación
- `getEstado(): EstadoTraslado` - Obtener estado del traslado
- `setEstado(EstadoTraslado estado): void` - Establecer estado del traslado
- `getPrioridad(): Integer` - Obtener prioridad del traslado
- `setPrioridad(Integer prioridad): void` - Establecer prioridad del traslado
- `validarReglas(): Boolean` - Validar reglas de negocio del traslado
- `registrar(): Boolean` - Registrar el traslado en el sistema
- `cancelar(String razon): void` - Cancelar el traslado con razón
- `completar(): void` - Marcar traslado como completado
- `calcularTiempoTotal(): Integer` - Calcular tiempo total del traslado

### Enumeraciones

#### EstadoPaciente
- `LEVE` - Paciente con síntomas leves
- `GRAVE` - Paciente con síntomas graves
- `CRITICO` - Paciente en estado crítico
- `NEONATAL` - Recién nacido en riesgo

#### TipoAmbulancia
- `BASICA` - Ambulancia básica para casos leves
- `MEDICALIZADA` - Ambulancia con personal médico para casos graves/críticos
- `NEONATAL` - Ambulancia especializada para neonatos

#### EstadoTraslado
- `SOLICITADO` - Traslado solicitado
- `ASIGNADO` - Ambulancia asignada
- `EN_CAMINO` - Ambulancia en camino al origen
- `EN_TRASLADO` - Paciente siendo trasladado
- `COMPLETADO` - Traslado completado
- `CANCELADO` - Traslado cancelado

### Relaciones y Cardinalidades

1. **Paciente → Traslado**: 1..* (Un paciente puede tener múltiples traslados)
2. **Hospital → Traslado**: 1..* (Un hospital puede recibir múltiples traslados)
3. **Ambulancia → Traslado**: 1..* (Una ambulancia puede realizar múltiples traslados)
4. **Traslado → Paciente**: 1 (Un traslado involucra exactamente un paciente)
5. **Traslado → Hospital**: 1 (Un traslado tiene exactamente un hospital destino)
6. **Traslado → Ambulancia**: 1 (Un traslado usa exactamente una ambulancia)

## Sintaxis Abstracta del DSL

### Invariantes del Sistema

1. **Invariante de Capacidad UCI:**
   ```
   Hospital.camasUCIDisponibles >= 0
   ```

2. **Invariante de Nivel de Complejidad:**
   ```
   Traslado.hospitalDestino.nivel >= Traslado.paciente.nivelRequerido
   ```

3. **Invariante de Disponibilidad de Ambulancia:**
   ```
   Traslado.ambulancia.disponible = true
   ```

4. **Invariante de Adecuación de Ambulancia:**
   ```
   Traslado.ambulancia.esAdecuada(Traslado.paciente.estado) = true
   ```

5. **Invariante de Estado del Traslado:**
   ```
   Traslado.estado in {SOLICITADO, ASIGNADO, EN_CAMINO, EN_TRASLADO, COMPLETADO, CANCELADO}
   ```

6. **Invariante de Prioridad:**
   ```
   Traslado.prioridad >= 1 and Traslado.prioridad <= 5
   ```

7. **Invariante de Fechas:**
   ```
   Traslado.fechaAsignacion >= Traslado.fechaSolicitud
   Traslado.fechaInicio >= Traslado.fechaAsignacion
   Traslado.fechaFin >= Traslado.fechaInicio
   ```

### Reglas de Negocio

1. **Regla de Asignación UCI:**
   - Pacientes críticos deben ser asignados a hospitales con camas UCI disponibles
   - Pacientes no críticos no pueden ocupar camas UCI

2. **Regla de Adecuación de Ambulancia:**
   - Pacientes críticos requieren ambulancia medicalizada
   - Pacientes neonatales requieren ambulancia neonatal
   - Pacientes leves pueden usar ambulancia básica

3. **Regla de Capacidad Hospitalaria:**
   - No se pueden asignar más pacientes críticos que camas UCI disponibles
   - No se pueden asignar más pacientes que la capacidad total del hospital

4. **Regla de Priorización:**
   - Pacientes críticos tienen prioridad 1
   - Pacientes graves tienen prioridad 2-3
   - Pacientes leves tienen prioridad 4-5

5. **Regla de Tiempo de Respuesta:**
   - Traslados de prioridad 1 deben ser asignados en máximo 5 minutos
   - Traslados de prioridad 2-3 deben ser asignados en máximo 15 minutos
   - Traslados de prioridad 4-5 deben ser asignados en máximo 30 minutos
