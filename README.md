# 🎓 SIRA - Sistema Integral de Registro Académico

## 📖 Descripción

SIRA (Sistema Integral de Registro Académico) es una aplicación de escritorio desarrollada en Python que permite registrar estudiantes, calcular automáticamente su promedio académico, determinar su estado de aprobación según criterios establecidos y visualizar estadísticas del curso mediante gráficos interactivos.

El sistema fue desarrollado como proyecto académico para la materia de Programación I de la carrera de Ingeniería en Sistemas.

## ✨ Características

* Registro de estudiantes.
* Cálculo automático de promedios.
* Cálculo automático de porcentaje de asistencia.
* Determinación del estado académico:

  * APROBADO
  * REPROBADO POR NOTA
  * REPROBADO POR ASISTENCIA
* Validación de datos ingresados.
* Tabla dinámica de estudiantes registrados.
* Gráfico de barras actualizado en tiempo real.
* Interfaz gráfica moderna desarrollada con Tkinter.
* Diseño visual con tema oscuro.

---

## 🛠 Tecnologías Utilizadas

* Python 3
* Tkinter
* Matplotlib

---

## ⚙️ Requisitos

Antes de ejecutar el proyecto es necesario tener instalado:

* Python 3.10 o superior
* Pip

Verificar instalación:

```bash
python --version
pip --version
```

---

## 📥 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Nyrell-cmd/Proyecto-SIRA-.git
```

### 2. Ingresar al proyecto

```bash
cd Proyecto-SIRA-
```

### 3. Instalar dependencias

```bash
pip install matplotlib
```

Tkinter ya viene incluido con la instalación estándar de Python.

---

## ▶️ Ejecución

Ejecutar el programa:

```bash
python sira_gui.py
```

o

```bash
py sira_gui.py
```

Al ejecutarlo se abrirá automáticamente la ventana principal de SIRA.

---

## 🧮 Funcionamiento

### Registro de Estudiantes

El usuario debe ingresar:

* Nombre del estudiante
* Número de clases programadas
* Número de asistencias
* Nota 1
* Nota 2
* Nota 3

### Cálculos Realizados

#### Promedio

Promedio = (Nota1 + Nota2 + Nota3) / 3

#### Asistencia

Asistencia = (Asistencias / Clases Programadas) × 100

### Estado Académico

| Condición                   | Resultado                |
| --------------------------- | ------------------------ |
| Asistencia menor al 80%     | REPROBADO POR ASISTENCIA |
| Promedio mayor o igual a 51 | APROBADO                 |
| Promedio menor a 51         | REPROBADO POR NOTA       |

---

## 📊 Visualización de Datos

El sistema genera automáticamente:

* Tabla de estudiantes registrados.
* Conteo de aprobados.
* Conteo de reprobados por nota.
* Conteo de reprobados por asistencia.
* Gráfico estadístico actualizado en tiempo real.

---

## 🎯 Objetivos del Proyecto

* Aplicar conceptos de Programación I.
* Implementar interfaces gráficas con Tkinter.
* Utilizar estructuras de datos dinámicas.
* Aplicar validación de datos.
* Generar visualizaciones mediante Matplotlib.

---

## 🚀 Posibles Mejoras Futuras

* Integración con SQLite.
* Exportación a PDF.
* Exportación a Excel.
* Gestión de múltiples cursos.
* Búsqueda y edición de estudiantes.
* Generación automática de reportes.

---

## 👥 Integrantes

* Onyl Harel Alcon Flores
* Miguel Choque Nina
* Jhostin Ignacio Gonzales Apaza
* Carlos Enrique Mamani Mamani
* Dariel Edison Huanca Esprella

---

## 🎓 Información Académica

Universidad: UNIFRANZ (UNIVERSIDAD PRIVADA FRANZ TAMAYO)

Carrera: Ingeniería en Sistemas

Materia: Programación I

Lugar: La Paz, Bolivia

Gestión: 2026

---

## 📜 Licencia

Proyecto desarrollado con fines académicos y educativos.

