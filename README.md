# 🛡️ Semana 6 - Administración PostgreSQL + NoSQL/MongoDB

## 📚 Descripción
Aplicación web interactiva desarrollada con Streamlit para el curso de Base de Datos I - Semana 6. Cubre administración avanzada de PostgreSQL (roles, permisos, backups) e introducción a NoSQL con MongoDB.

## 🚀 Características

### PostgreSQL Administration
- **Gestión de Roles y Usuarios:** CREATE ROLE, GRANT/REVOKE
- **Principio de Privilegio Mínimo:** Mejores prácticas de seguridad
- **Backups y Restauración:** pg_dump, pg_restore, estrategias
- **Ejercicios Guiados:** 5 ejercicios prácticos paso a paso
- **Simulación de Políticas:** Caso práctico de sistema académico

### NoSQL & MongoDB
- **Modelo de Documentos:** Conceptos y características
- **Operaciones Básicas:** CRUD operations en MongoDB
- **Índices y Rendimiento:** Optimización de consultas
- **Comparativa SQL vs NoSQL:** Ventajas y desventajas

### Funcionalidades Adicionales
- **Modo Docente:** Soluciones y notas para instructores
- **Progreso Persistente:** Seguimiento de ejercicios completados
- **Archivos Descargables:** Scripts SQL y cheat-sheets
- **Interfaz Responsive:** Diseño moderno y académico

## 🛠️ Instalación y Uso

### Requisitos
- Python 3.8+
- Streamlit
- Pandas

### Instalación
```bash
# Clonar el repositorio
git clone https://github.com/mister-ty/Semana6_CDB.git
cd Semana6_CDB

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
streamlit run wsix.py
```

### Acceso
La aplicación estará disponible en: `http://localhost:8501`

## 📁 Estructura del Proyecto

```
Semana6_CDB/
├── wsix.py                 # Aplicación principal Streamlit
├── requirements.txt        # Dependencias Python
├── README.md              # Este archivo
└── assets/                # Recursos adicionales (si los hay)
```

## 🎯 Objetivos de Aprendizaje

- Crear y gestionar roles con permisos específicos en PostgreSQL
- Aplicar GRANT/REVOKE siguiendo el principio de privilegio mínimo
- Diseñar e implementar un plan básico de respaldos y restauración
- Comprender el enfoque de documentos en MongoDB y sus casos de uso

## 📋 Contenido del Curso

### 1. Conceptos PostgreSQL
- Roles de inicio de sesión vs roles de permisos
- Principio de privilegio mínimo
- GRANT/REVOKE sobre tablas y funciones
- Autenticación y configuración de seguridad

### 2. Backups y Restauración
- Tipos de backup (full, incremental)
- Herramientas pg_dump y pg_restore
- Estrategias de backup recomendadas
- Checklist de mejores prácticas

### 3. Ejercicios Guiados
- Crear usuario con LOGIN
- Rol de solo lectura
- Permisos SELECT en tablas
- Revocar permisos
- Plan de backup

### 4. Simulación de Políticas
- Caso práctico: Sistema académico universitario
- Matriz de permisos para diferentes perfiles
- Generación automática de código SQL

### 5. NoSQL & MongoDB
- Modelo de documentos y JSON/BSON
- Operaciones CRUD básicas
- Índices y optimización
- Comparativa con bases de datos relacionales

## 🔧 Modo Docente

La aplicación incluye un "Modo Docente" que permite:
- Revelar soluciones a los ejercicios
- Acceder a notas adicionales
- Generar código SQL automáticamente
- Gestionar el progreso de los estudiantes

## 📥 Archivos Descargables

La aplicación incluye archivos de referencia descargables:
- `roles_permisos.sql`: Ejemplos de creación de roles y permisos
- `backup_restore.sql`: Comandos y estrategias de respaldo
- `nosql_mongo_cheatsheet.txt`: Resumen rápido de MongoDB

## 🤝 Contribuciones

Este proyecto es parte del curso de Base de Datos I. Las contribuciones son bienvenidas para:
- Mejoras en la interfaz de usuario
- Nuevos ejercicios prácticos
- Corrección de errores
- Documentación adicional

## 📄 Licencia

Este proyecto está desarrollado para fines educativos como parte del curso de Base de Datos I.

## 👨‍💻 Autor

Desarrollado para el curso de Base de Datos I - Universidad

---

**Nota:** Esta aplicación es puramente educativa y no incluye conexiones reales a bases de datos por defecto. Los ejercicios son conceptuales y están diseñados para aprendizaje.
