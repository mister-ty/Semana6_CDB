import streamlit as st
import datetime
import time

# Configuración de la página
st.set_page_config(
    page_title="BD I - Semana 6 | Administración + NoSQL",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Archivos descargables (como strings internos)
ROLES_PERMISOS_SQL = """-- Crear usuario con login
CREATE ROLE user_demo LOGIN PASSWORD 'Cambiar@123';

-- Crear rol de solo lectura
CREATE ROLE rol_lectura NOLOGIN;

-- Conceder permisos de lectura a rol_lectura (ejemplo sobre esquema público)
GRANT SELECT ON ALL TABLES IN SCHEMA public TO rol_lectura;

-- Que todo lo nuevo en public herede SELECT para rol_lectura
ALTER DEFAULT PRIVILEGES IN SCHEMA public
GRANT SELECT ON TABLES TO rol_lectura;

-- Asignar rol al usuario
GRANT rol_lectura TO user_demo;

-- Revocar un permiso (ejemplo)
REVOKE SELECT ON TABLE public.sensitive_table FROM user_demo;"""

BACKUP_RESTORE_SQL = """-- pg_dump (estructura + datos) a archivo .sql
-- En terminal/shell:
-- pg_dump -U postgres -d mi_base -F p -f backup_full.sql

-- pg_dump solo estructura
-- pg_dump -U postgres -d mi_base -s -f backup_schema.sql

-- pg_dump solo datos
-- pg_dump -U postgres -d mi_base -a -f backup_data.sql

-- Restauración desde .sql con psql:
-- psql -U postgres -d nueva_base -f backup_full.sql

-- Formato propietario (custom) y pg_restore:
-- pg_dump -U postgres -d mi_base -F c -f backup_full.dump
-- createdb -U postgres nueva_base
-- pg_restore -U postgres -d nueva_base backup_full.dump

-- Recomendaciones:
-- - Verificar backups (restaurar en entorno de prueba)
-- - Definir frecuencia y retención
-- - Almacenamiento seguro (otra máquina/nube)
-- - Planificar ventana de restauración y validaciones post-restore"""

NOSQL_CHEATSHEET = """NoSQL (MongoDB) – Resumen rápido
- Modelo: documentos (JSON/BSON), esquema flexible.
- Casos de uso: datos semiestructurados, alto volumen de lecturas/escrituras, iteración rápida.
- Insertar:
  db.alumnos.insertOne({ nombre: "Ana", email: "ana@uni.edu", ciudad: "Medellín" })
- Consultar:
  db.alumnos.find({ ciudad: "Medellín" }, { nombre: 1, email: 1, _id: 0 })
- Actualizar:
  db.alumnos.updateOne({ email: "ana@uni.edu" }, { $set: { ciudad: "Bogotá" } })
- Eliminar:
  db.alumnos.deleteOne({ email: "ana@uni.edu" })
- Índices:
  db.alumnos.createIndex({ email: 1 })
- Comparativa rápida con relacional:
  * Pros: flexibilidad, evolución de esquema, documentos autosuficientes.
  * Contras: uniones no nativas, consistencia transaccional diferente, diseño por consultas."""

# Inicialización del session_state
def init_session_state():
    if 'ejercicios_completados' not in st.session_state:
        st.session_state.ejercicios_completados = {f'ejercicio_{i}': False for i in range(1, 6)}
    if 'modo_docente' not in st.session_state:
        st.session_state.modo_docente = False
    if 'soluciones_reveladas' not in st.session_state:
        st.session_state.soluciones_reveladas = {f'ejercicio_{i}': False for i in range(1, 6)}

# CSS para estilos
def load_css():
    st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
    }
    .progress-container {
        background: #f8fafc;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #e2e8f0;
        margin: 1rem 0;
    }
    .exercise-box {
        background: #f1f5f9;
        padding: 1.5rem;
        border-radius: 8px;
        border-left: 4px solid #3b82f6;
        margin: 1rem 0;
    }
    .warning-box {
        background: #fef3c7;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #f59e0b;
        margin: 1rem 0;
    }
    .success-box {
        background: #d1fae5;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #10b981;
        margin: 1rem 0;
    }
    .docente-only {
        background: #fee2e2;
        padding: 1rem;
        border-radius: 8px;
        border: 2px dashed #ef4444;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
def render_sidebar():
    with st.sidebar:
        # Logo placeholder
        st.markdown("### 🛡️ Base de Datos I")
        st.markdown("**Universidad** - Taller Práctico")
        st.markdown("---")
        
        # Información del curso
        st.markdown("**Curso:** Base de Datos I")
        st.markdown("**Semana:** 6")
        st.markdown("**Tema:** Administración + NoSQL")
        st.markdown("---")
        
        # Toggle modo docente
        st.session_state.modo_docente = st.toggle("Modo Docente", 
                                                  value=st.session_state.modo_docente)
        
        if st.session_state.modo_docente:
            st.markdown('<div class="success-box">Soluciones habilitadas</div>', 
                       unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Selector de vista
        vistas = [
            "Inicio",
            "Conceptos PostgreSQL", 
            "Backups y Restauración",
            "Ejercicios Guiados",
            "Simulación de Políticas",
            "NoSQL & MongoDB",
            "Cheat-sheet & Descargas"
        ]
        
        vista_seleccionada = st.selectbox("Seleccionar vista:", vistas, index=0)
        
        st.markdown("---")
        
        # Progreso
        total_ejercicios = len(st.session_state.ejercicios_completados)
        completados = sum(st.session_state.ejercicios_completados.values())
        progreso = completados / total_ejercicios if total_ejercicios > 0 else 0
        
        st.markdown("### Progreso")
        st.progress(progreso)
        st.markdown(f"**{completados}/{total_ejercicios}** ejercicios completados")
        
        # Reiniciar progreso
        if st.button("Reiniciar Progreso"):
            if st.button("Confirmar reinicio"):
                for key in st.session_state.ejercicios_completados:
                    st.session_state.ejercicios_completados[key] = False
                for key in st.session_state.soluciones_reveladas:
                    st.session_state.soluciones_reveladas[key] = False
                st.rerun()
        
        return vista_seleccionada

# Página de inicio
def render_inicio():
    st.markdown("""
    <div class="main-header">
        <h1>🛡️ Semana 6 – Administración (Roles, Permisos, Backups) + NoSQL/MongoDB</h1>
        <p>Gestión avanzada de PostgreSQL y introducción a bases de datos NoSQL</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Objetivos de Aprendizaje")
        st.markdown("""
        - **Administración de usuarios:** Crear y gestionar roles con permisos específicos
        - **Seguridad en PostgreSQL:** Aplicar GRANT/REVOKE siguiendo el principio de privilegio mínimo
        - **Estrategias de backup:** Diseñar e implementar un plan básico de respaldos y restauración
        - **Introducción a NoSQL:** Comprender el enfoque de documentos en MongoDB y sus casos de uso
        """)
        
        st.markdown("### Logros por Alcanzar")
        logros = [
            "CREATE ROLE y gestión de usuarios",
            "GRANT/REVOKE para control de acceso",
            "pg_dump/pg_restore para backups",
            "Principios de seguridad en BD",
            "Concepto NoSQL y modelo de documentos",
            "Operaciones básicas en MongoDB"
        ]
        
        for logro in logros:
            st.markdown(f"• {logro}")
    
    with col2:
        st.markdown("### Progreso General")
        
        # Checklist de progreso
        objetivos_checklist = [
            "Conceptos de roles y permisos",
            "Estrategias de backup",
            "Ejercicios de administración",
            "Simulación de políticas",
            "Introducción a NoSQL"
        ]
        
        st.markdown('<div class="progress-container">', unsafe_allow_html=True)
        for i, objetivo in enumerate(objetivos_checklist, 1):
            checked = st.checkbox(objetivo, key=f"objetivo_{i}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Estadísticas
        total_ejercicios = len(st.session_state.ejercicios_completados)
        completados = sum(st.session_state.ejercicios_completados.values())
        
        st.metric("Ejercicios Completados", f"{completados}/{total_ejercicios}")

# Conceptos PostgreSQL
def render_conceptos():
    st.header("Conceptos PostgreSQL - Roles, Permisos y Seguridad")
    
    tab1, tab2, tab3 = st.tabs([" Roles y Usuarios", " Permisos", "Seguridad"])
    
    with tab1:
        st.markdown("### Roles de Inicio de Sesión vs Roles de Permisos")
        st.markdown("""
        En PostgreSQL, los **roles** son entidades que pueden poseer objetos de base de datos y tener privilegios:
        
        - **Rol con LOGIN:** Puede conectarse a la base de datos (equivale a un "usuario")
        - **Rol sin LOGIN:** Grupo de permisos que se asigna a otros roles
        """)
        
        st.code("""
-- Crear un usuario que puede conectarse
CREATE ROLE usuario_ventas LOGIN PASSWORD 'password123';

-- Crear un rol de permisos (grupo)
CREATE ROLE rol_vendedor NOLOGIN;

-- Asignar el rol al usuario
GRANT rol_vendedor TO usuario_ventas;
        """, language="sql")
        
        st.markdown("### Principio de Privilegio Mínimo")
        st.markdown("""
        **Concepto clave:** Otorgar únicamente los permisos mínimos necesarios para que cada usuario 
        pueda realizar su trabajo. Esto reduce el riesgo de accesos no autorizados y errores accidentales.
        """)
        
        st.markdown("""
        **Buenas prácticas:**
        - Crear roles específicos por función (lectura, escritura, administración)
        - No usar superusuarios para tareas rutinarias
        - Revisar y auditar permisos periódicamente
        """)
    
    with tab2:
        st.markdown("### GRANT/REVOKE sobre Tablas y Funciones")
        
        st.markdown("#### Otorgar Permisos (GRANT)")
        st.code("""
-- Permiso de lectura en una tabla específica
GRANT SELECT ON tabla_clientes TO rol_vendedor;

-- Múltiples permisos en una tabla
GRANT SELECT, INSERT, UPDATE ON tabla_productos TO rol_inventario;

-- Permisos en todas las tablas de un esquema
GRANT SELECT ON ALL TABLES IN SCHEMA ventas TO rol_reportes;

-- Permisos automáticos para tablas futuras
ALTER DEFAULT PRIVILEGES IN SCHEMA ventas 
GRANT SELECT ON TABLES TO rol_reportes;
        """, language="sql")
        
        st.markdown("#### Revocar Permisos (REVOKE)")
        st.code("""
-- Revocar permiso específico
REVOKE INSERT ON tabla_clientes FROM usuario_temporal;

-- Revocar todos los permisos en una tabla
REVOKE ALL PRIVILEGES ON tabla_confidencial FROM rol_vendedor;

-- Revocar permisos en cascada
REVOKE SELECT ON tabla_ventas FROM rol_vendedor CASCADE;
        """, language="sql")
    
    with tab3:
        st.markdown("### Autenticación y Configuración")
        st.markdown("""
        PostgreSQL soporta varios métodos de autenticación configurados en `pg_hba.conf`:
        
        - **md5/scram-sha-256:** Autenticación por contraseña cifrada
        - **trust:** Sin autenticación (solo para desarrollo local)
        - **peer:** Autenticación por usuario del sistema operativo
        - **ldap:** Integración con Active Directory/LDAP
        """)
        
        st.markdown("""
        ### Configuración de Seguridad
        
        **Archivos importantes:**
        - `postgresql.conf`: Configuración general del servidor
        - `pg_hba.conf`: Reglas de autenticación de clientes
        """)
        
        st.markdown('<div class="warning-box">⚠️ <strong>Recordatorio:</strong> Nunca exponer credenciales en código fuente ni usar contraseñas débiles en producción.</div>', unsafe_allow_html=True)

# Backups y Restauración
def render_backups():
    st.header("Backups y Restauración")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("### ¿Por qué respaldar?")
        st.markdown("""
        Los backups son esenciales para:
        - **Recuperación ante desastres:** Fallos de hardware, corrupción de datos
        - **Errores humanos:** Eliminación accidental de datos importantes
        - **Cumplimiento normativo:** Muchas industrias requieren políticas de backup
        - **Migración y desarrollo:** Clonar entornos para testing
        """)
        
        st.markdown("### Tipos de Backup")
        st.markdown("""
        **Full (Completo):** Toda la base de datos, más simple pero consume más espacio.
        
        **Incremental:** Solo cambios desde el último backup, más eficiente pero complejo.
        
        **Lógico vs Físico:**
        - **Lógico:** `pg_dump` - SQL legible, portátil entre versiones
        - **Físico:** Copia de archivos del cluster, más rápido para BD grandes
        """)
    
    with col2:
        st.markdown("### Checklist de Estrategia")
        checklist_items = [
            "Definir frecuencia de backup",
            "Establecer retención (cuánto tiempo guardar)",
            "Probar restauración regularmente",
            "Almacenamiento seguro (fuera del servidor)",
            "Documentar procedimientos",
            "Monitoreo de backups exitosos",
            "Plan de recuperación ante desastres"
        ]
        
        st.markdown('<div class="progress-container">', unsafe_allow_html=True)
        for i, item in enumerate(checklist_items):
            st.checkbox(item, key=f"backup_check_{i}")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("### Comandos Esenciales")
    
    tab1, tab2, tab3 = st.tabs(["pg_dump", "pg_restore", "Estrategias"])
    
    with tab1:
        st.markdown("#### pg_dump - Crear Backups")
        st.code("""
# Backup completo en formato SQL
pg_dump -U postgres -d mi_base -f backup_completo.sql

# Solo estructura (schema)
pg_dump -U postgres -d mi_base -s -f backup_schema.sql

# Solo datos
pg_dump -U postgres -d mi_base -a -f backup_data.sql

# Formato custom (binario, comprimido)
pg_dump -U postgres -d mi_base -F c -f backup.dump

# Con compresión adicional
pg_dump -U postgres -d mi_base -F c -Z 9 -f backup_compressed.dump
        """, language="bash")
    
    with tab2:
        st.markdown("#### Restauración")
        st.code("""
# Restaurar desde archivo SQL
psql -U postgres -d nueva_base -f backup_completo.sql

# Restaurar desde formato custom
pg_restore -U postgres -d nueva_base backup.dump

# Restaurar solo tabla específica
pg_restore -U postgres -d nueva_base -t tabla_especifica backup.dump

# Restaurar creando la base de datos
createdb nueva_base
pg_restore -U postgres -d nueva_base backup.dump
        """, language="bash")
    
    with tab3:
        st.markdown("#### Estrategia Recomendada")
        st.markdown("""
        **Frecuencia sugerida:**
        - Backup completo: Semanal
        - Backup incremental: Diario
        - WAL archiving: Continuo (para recovery point-in-time)
        
        **Retención:**
        - Backups diarios: 30 días
        - Backups semanales: 12 semanas
        - Backups mensuales: 12 meses
        
        **Almacenamiento:**
        - Copia local para recuperación rápida
        - Copia remota para disasters recovery
        - Verificación de integridad regular
        """)

# Ejercicios Guiados
def render_ejercicios():
    st.header("Ejercicios Guiados - Administración")
    
    ejercicios = [
        {
            "titulo": "Ejercicio 1: Crear Usuario con LOGIN",
            "enunciado": "Crea un usuario llamado 'analista_datos' que pueda conectarse a la base de datos con la contraseña 'Segura123!'",
            "pista": "Usa CREATE ROLE con las opciones LOGIN y PASSWORD",
            "solucion": "CREATE ROLE analista_datos LOGIN PASSWORD 'Segura123!';"
        },
        {
            "titulo": "Ejercicio 2: Rol de Solo Lectura",
            "enunciado": "Crea un rol llamado 'rol_lectura' que NO pueda hacer login y asígnalo al usuario 'analista_datos'",
            "pista": "Primero crea el rol con NOLOGIN, luego usa GRANT para asignarlo",
            "solucion": """CREATE ROLE rol_lectura NOLOGIN;
GRANT rol_lectura TO analista_datos;"""
        },
        {
            "titulo": "Ejercicio 3: Permisos SELECT en Tablas",
            "enunciado": "Otorga permisos de SELECT sobre todas las tablas del esquema 'public' al rol 'rol_lectura'",
            "pista": "Usa GRANT SELECT ON ALL TABLES IN SCHEMA",
            "solucion": "GRANT SELECT ON ALL TABLES IN SCHEMA public TO rol_lectura;"
        },
        {
            "titulo": "Ejercicio 4: Revocar Permisos",
            "enunciado": "Un empleado cambió de área. Revoca todos los permisos del usuario 'empleado_temp' en la tabla 'datos_confidenciales'",
            "pista": "Usa REVOKE ALL PRIVILEGES para remover todos los permisos",
            "solucion": "REVOKE ALL PRIVILEGES ON datos_confidenciales FROM empleado_temp;"
        },
        {
            "titulo": "Ejercicio 5: Plan de Backup",
            "enunciado": "Escribe un comando pg_dump para hacer backup completo de la base 'empresa' en formato custom comprimido",
            "pista": "Usa -F c para formato custom y -Z para compresión",
            "solucion": "pg_dump -U postgres -d empresa -F c -Z 9 -f backup_empresa.dump"
        }
    ]
    
    for i, ejercicio in enumerate(ejercicios, 1):
        key = f"ejercicio_{i}"
        
        st.markdown(f'<div class="exercise-box">', unsafe_allow_html=True)
        st.markdown(f"### {ejercicio['titulo']}")
        st.markdown(f"**Enunciado:** {ejercicio['enunciado']}")
        
        # Pista expandible
        with st.expander("Ver pista"):
            st.markdown(f"**Pista:** {ejercicio['pista']}")
        
        # Área de código para respuesta
        st.markdown("**Tu solución:**")
        respuesta = st.text_area("Escribe tu código SQL aquí:", key=f"respuesta_{key}", height=100)
        
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            if st.button(f"Marcar como listo", key=f"completar_{key}"):
                st.session_state.ejercicios_completados[key] = True
                st.success("¡Ejercicio marcado como completado!")
        
        with col2:
            if st.session_state.ejercicios_completados[key]:
                st.markdown("**Completado**")
            else:
                st.markdown("**Pendiente**")
        
        # Solución (solo en modo docente)
        if st.session_state.modo_docente:
            with col3:
                if st.button(f"Ver solución", key=f"solucion_{key}"):
                    st.session_state.soluciones_reveladas[key] = True
            
            if st.session_state.soluciones_reveladas[key]:
                st.markdown('<div class="docente-only"><strong>Solución sugerida (Modo Docente):</strong></div>', unsafe_allow_html=True)
                st.code(ejercicio['solucion'], language="sql")
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown("---")

# Simulación de Políticas
def render_simulacion():
    st.header("Simulación de Políticas - Caso Práctico")
    
    st.markdown("""
    ### Escenario: Sistema Académico Universitario
    
    Diseña los permisos para tres tipos de usuarios en un sistema de gestión académica:
    """)
    
    # Definir perfiles y tablas
    perfiles = ["Administrador", "Profesor", "Estudiante"]
    tablas = ["estudiantes", "cursos", "inscripciones", "calificaciones", "horarios"]
    operaciones = ["SELECT", "INSERT", "UPDATE", "DELETE"]
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Matriz de Permisos")
        
        # Crear matriz de permisos
        permisos_matriz = {}
        for perfil in perfiles:
            permisos_matriz[perfil] = {}
            st.markdown(f"#### {perfil}")
            
            for tabla in tablas:
                permisos_matriz[perfil][tabla] = []
                cols = st.columns(len(operaciones))
                
                for j, operacion in enumerate(operaciones):
                    with cols[j]:
                        key = f"{perfil}_{tabla}_{operacion}"
                        if st.checkbox(f"{operacion}", key=key):
                            permisos_matriz[perfil][tabla].append(operacion)
                
                # Mostrar resumen de permisos para esta tabla
                if permisos_matriz[perfil][tabla]:
                    st.markdown(f"**{tabla}:** {', '.join(permisos_matriz[perfil][tabla])}")
                else:
                    st.markdown(f"**{tabla}:** Sin permisos")
            
            st.markdown("---")
    
    with col2:
        st.markdown("### Sugerencias por Perfil")
        
        st.markdown("""
        **Administrador:**
        - Todos los permisos en todas las tablas
        - Gestión completa del sistema
        
        **Profesor:**
        - SELECT en estudiantes, cursos, horarios
        - INSERT/UPDATE en calificaciones
        - SELECT en inscripciones de sus cursos
        
        **Estudiante:**
        - SELECT en cursos, horarios
        - SELECT limitado en sus propias calificaciones
        - INSERT en inscripciones (solo sus datos)
        """)
        
        if st.button("Aplicar Sugerencias"):
            st.info("Sugerencias aplicadas como referencia")
    
    # Generar código SQL (modo docente)
    if st.session_state.modo_docente:
        st.markdown('<div class="docente-only"><strong>Código SQL Generado (Modo Docente):</strong></div>', unsafe_allow_html=True)
        
        with st.expander("Ver código SQL generado"):
            codigo_sql = "-- Código SQL generado automáticamente\n\n"
            
            for perfil in perfiles:
                rol_name = perfil.split()[1].lower()  # Extraer nombre del rol
                codigo_sql += f"-- Crear rol para {perfil}\n"
                codigo_sql += f"CREATE ROLE rol_{rol_name} NOLOGIN;\n\n"
                
                for tabla in tablas:
                    if permisos_matriz[perfil][tabla]:
                        permisos_str = ", ".join(permisos_matriz[perfil][tabla])
                        codigo_sql += f"GRANT {permisos_str} ON {tabla} TO rol_{rol_name};\n"
                
                codigo_sql += "\n"
            
            st.code(codigo_sql, language="sql")

# NoSQL & MongoDB
def render_nosql():
    st.header("NoSQL & MongoDB - Introducción")
    
    tab1, tab2, tab3, tab4 = st.tabs(["Conceptos", "Comparativa", "Operaciones", "Índices"])
    
    with tab1:
        st.markdown("### Modelo de Documentos")
        st.markdown("""
        **NoSQL** (Not Only SQL) agrupa tecnologías de bases de datos que no siguen el modelo relacional tradicional.
        
        **MongoDB** usa el modelo de documentos:
        - **Documento:** Unidad básica de datos (similar a un registro)
        - **Colección:** Grupo de documentos (similar a una tabla)
        - **JSON/BSON:** Formato de almacenamiento flexible
        """)
        
        st.markdown("#### Características Principales")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Ventajas:**
            - Esquema flexible
            - Escalabilidad horizontal
            - Documentos autosuficientes
            - Desarrollo ágil
            """)
        
        with col2:
            st.markdown("""
            **Consideraciones:**
            - Consistencia eventual
            - Sin JOINs nativos
            - Curva de aprendizaje
            - Diseño por consultas
            """)
        
        st.markdown("### Casos de Uso Típicos")
        st.markdown("""
        - **Catálogos de productos:** Esquemas variables por categoría
        - **Gestión de contenido:** CMS, blogs, wikis
        - **Internet de las cosas (IoT):** Sensores con datos heterogéneos
        - **Análisis en tiempo real:** Logs, métricas, eventos
        - **Aplicaciones móviles:** Sincronización offline/online
        """)
    
    with tab2:
        st.markdown("### Relacional vs Documentos")
        
        # Tabla comparativa
        comparacion = {
            "Aspecto": ["Estructura", "Esquema", "Escalabilidad", "Consistencia", "Consultas", "Transacciones"],
            "Relacional (PostgreSQL)": [
                "Tablas con filas/columnas",
                "Fijo y predefinido", 
                "Vertical (mejor hardware)",
                "ACID fuerte",
                "SQL potente con JOINs",
                "ACID completo"
            ],
            "Documentos (MongoDB)": [
                "Documentos JSON flexibles",
                "Dinámico y flexible",
                "Horizontal (más servidores)", 
                "Eventual (configurable)",
                "Consultas por documento",
                "A nivel de documento"
            ]
        }
        
        import pandas as pd
        df = pd.DataFrame(comparacion)
        st.dataframe(df, use_container_width=True)
        
        st.markdown("### Ejemplo: Alumno en ambos modelos")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Modelo Relacional:**")
            st.code("""
-- Tabla estudiantes
CREATE TABLE estudiantes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    email VARCHAR(100),
    carrera_id INTEGER
);

-- Tabla direcciones
CREATE TABLE direcciones (
    id SERIAL PRIMARY KEY,
    estudiante_id INTEGER,
    calle VARCHAR(200),
    ciudad VARCHAR(100)
);
            """, language="sql")
        
        with col2:
            st.markdown("**Modelo Documentos:**")
            st.code("""
{
  "_id": ObjectId("..."),
  "nombre": "Ana García",
  "email": "ana@uni.edu",
  "carrera": "Ingeniería de Sistemas",
  "direccion": {
    "calle": "Calle 123 #45-67",
    "ciudad": "Medellín",
    "codigo_postal": "050001"
  },
  "cursos": [
    {"codigo": "BD001", "nombre": "Base de Datos I"},
    {"codigo": "PR002", "nombre": "Programación II"}
  ]
}
            """, language="json")
    
    with tab3:
        st.markdown("### Operaciones Básicas en MongoDB")
        
        st.markdown("#### Insertar Documentos")
        st.code("""
// Insertar un documento
db.alumnos.insertOne({
  nombre: "Ana García",
  email: "ana@uni.edu",
  ciudad: "Medellín",
  edad: 20
});

// Insertar múltiples documentos
db.alumnos.insertMany([
  {nombre: "Carlos López", email: "carlos@uni.edu", ciudad: "Bogotá"},
  {nombre: "María Rodríguez", email: "maria@uni.edu", ciudad: "Cali"}
]);
        """, language="javascript")
        
        st.markdown("#### Consultar Documentos")
        st.code("""
// Encontrar todos los documentos
db.alumnos.find();

// Filtrar por criterio
db.alumnos.find({ciudad: "Medellín"});

// Proyección (seleccionar campos)
db.alumnos.find(
  {ciudad: "Medellín"}, 
  {nombre: 1, email: 1, _id: 0}
);

// Consulta con operadores
db.alumnos.find({edad: {$gte: 18}});
        """, language="javascript")
        
        st.markdown("#### Actualizar y Eliminar")
        st.code("""
// Actualizar un documento
db.alumnos.updateOne(
  {email: "ana@uni.edu"},
  {$set: {ciudad: "Bogotá", edad: 21}}
);

// Actualizar múltiples documentos
db.alumnos.updateMany(
  {ciudad: "Medellín"},
  {$set: {region: "Antioquia"}}
);

// Eliminar un documento
db.alumnos.deleteOne({email: "ana@uni.edu"});

// Eliminar múltiples documentos
db.alumnos.deleteMany({edad: {$lt: 18}});
        """, language="javascript")
    
    with tab4:
        st.markdown("### Índices en MongoDB")
        st.markdown("""
        Los índices mejoran el rendimiento de las consultas, similar a PostgreSQL:
        """)
        
        st.code("""
// Crear índice simple
db.alumnos.createIndex({email: 1});

// Índice compuesto
db.alumnos.createIndex({ciudad: 1, edad: -1});

// Índice de texto para búsquedas
db.alumnos.createIndex({nombre: "text"});

// Ver índices existentes
db.alumnos.getIndexes();

// Eliminar índice
db.alumnos.dropIndex({email: 1});
        """, language="javascript")
        
        st.markdown("#### Mejores Prácticas")
        st.markdown("""
        - **Indexar campos de consulta frecuente:** email, ID de usuario
        - **Índices compuestos:** Para consultas con múltiples criterios
        - **Monitorear rendimiento:** Usar explain() para analizar consultas
        - **Evitar sobreindexación:** Cada índice consume espacio y tiempo en escritura
        """)
        
        st.markdown('<div class="warning-box"><strong>Nota:</strong> Esta es una introducción conceptual. En producción se requiere instalación y configuración de MongoDB.</div>', unsafe_allow_html=True)

# Cheat-sheet & Descargas
def render_cheatsheet():
    st.header("Cheat-sheet & Descargas")
    
    tab1, tab2, tab3 = st.tabs(["Comandos PostgreSQL", "Comandos MongoDB", "Descargas"])
    
    with tab1:
        st.markdown("### Comandos Esenciales PostgreSQL")
        
        comandos_pg = {
            "Comando": [
                "CREATE ROLE", "ALTER ROLE", "GRANT", "REVOKE", 
                "pg_dump", "pg_restore", "psql", "createdb"
            ],
            "Descripción": [
                "Crear usuario o rol de permisos",
                "Modificar propiedades de un rol",
                "Otorgar permisos a usuarios/roles",
                "Revocar permisos de usuarios/roles",
                "Crear backup de base de datos",
                "Restaurar backup en formato custom",
                "Cliente de línea de comandos",
                "Crear nueva base de datos"
            ],
            "Ejemplo": [
                "CREATE ROLE usuario LOGIN PASSWORD 'pass';",
                "ALTER ROLE usuario PASSWORD 'nueva_pass';",
                "GRANT SELECT ON tabla TO usuario;",
                "REVOKE INSERT ON tabla FROM usuario;",
                "pg_dump -d base -f backup.sql",
                "pg_restore -d base backup.dump",
                "psql -d base -f script.sql",
                "createdb nueva_base"
            ]
        }
        
        import pandas as pd
        df_pg = pd.DataFrame(comandos_pg)
        st.dataframe(df_pg, use_container_width=True)
    
    with tab2:
        st.markdown("### Comandos Esenciales MongoDB")
        
        comandos_mongo = {
            "Comando": [
                "insertOne", "insertMany", "find", "findOne",
                "updateOne", "updateMany", "deleteOne", "deleteMany",
                "createIndex", "dropIndex"
            ],
            "Descripción": [
                "Insertar un documento",
                "Insertar múltiples documentos",
                "Buscar documentos con criterios",
                "Buscar un documento específico",
                "Actualizar un documento",
                "Actualizar múltiples documentos",
                "Eliminar un documento",
                "Eliminar múltiples documentos",
                "Crear índice en campo",
                "Eliminar índice"
            ],
            "Ejemplo": [
                "db.col.insertOne({campo: 'valor'})",
                "db.col.insertMany([{}, {}])",
                "db.col.find({campo: 'valor'})",
                "db.col.findOne({_id: ObjectId('...')})",
                "db.col.updateOne({}, {$set: {}})",
                "db.col.updateMany({}, {$set: {}})",
                "db.col.deleteOne({campo: 'valor'})",
                "db.col.deleteMany({campo: 'valor'})",
                "db.col.createIndex({campo: 1})",
                "db.col.dropIndex({campo: 1})"
            ]
        }
        
        df_mongo = pd.DataFrame(comandos_mongo)
        st.dataframe(df_mongo, use_container_width=True)
    
    with tab3:
        st.markdown("### Archivos de Referencia")
        st.markdown("Descarga los siguientes archivos para usar como referencia:")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("#### Roles y Permisos")
            st.download_button(
                label="📥 Descargar roles_permisos.sql",
                data=ROLES_PERMISOS_SQL,
                file_name="roles_permisos.sql",
                mime="text/sql"
            )
            st.markdown("*Ejemplos de creación de roles y asignación de permisos*")
        
        with col2:
            st.markdown("#### Backup y Restore")
            st.download_button(
                label="📥 Descargar backup_restore.sql",
                data=BACKUP_RESTORE_SQL,
                file_name="backup_restore.sql", 
                mime="text/sql"
            )
            st.markdown("*Comandos y estrategias de respaldo*")
        
        with col3:
            st.markdown("#### NoSQL Cheat-sheet")
            st.download_button(
                label="📥 Descargar nosql_mongo_cheatsheet.txt",
                data=NOSQL_CHEATSHEET,
                file_name="nosql_mongo_cheatsheet.txt",
                mime="text/plain"
            )
            st.markdown("*Resumen rápido de MongoDB*")
        
        st.markdown("---")
        st.markdown("### Recursos Adicionales Recomendados")
        st.markdown("""
        - **Documentación oficial PostgreSQL:** [postgresql.org/docs](https://postgresql.org/docs)
        - **Documentación oficial MongoDB:** [docs.mongodb.com](https://docs.mongodb.com)
        - **Tutorial interactivo PostgreSQL:** pgexercises.com
        - **MongoDB University:** Cursos gratuitos en university.mongodb.com
        """)


# Función principal
def main():
    init_session_state()
    load_css()
    
    # Título en la parte superior
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0; border-bottom: 2px solid #e2e8f0; margin-bottom: 2rem;">
        <h1 style="color: #1e3a8a; margin: 0;">🛡️ Base de Datos I - Semana 6</h1>
        <p style="color: #64748b; margin: 0;">Administración (Roles/Permisos/Backups) + NoSQL/MongoDB</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar y vista seleccionada
    vista = render_sidebar()
    
    # Renderizar vista correspondiente
    if vista == "Inicio":
        render_inicio()
    elif vista == "Conceptos PostgreSQL":
        render_conceptos()
    elif vista == "Backups y Restauración":
        render_backups()
    elif vista == "Ejercicios Guiados":
        render_ejercicios()
    elif vista == "Simulación de Políticas":
        render_simulacion()
    elif vista == "NoSQL & MongoDB":
        render_nosql()
    elif vista == "Cheat-sheet & Descargas":
        render_cheatsheet()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #64748b; padding: 1rem;">
        <p><strong>Recordatorio:</strong> Practica el principio de privilegio mínimo y siempre prueba tus backups</p>
        <p>Desarrollado con Streamlit para Base de Datos I</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()