# Arquitectura de AsistQR

## Estructura Modular

El proyecto está dividido en módulos para mejor mantenibilidad, testabilidad y escalabilidad:

```
main.py              Point of entry - Minimal (30 líneas)
├── config.py        (65 líneas) - Configuration, colors, Telegram settings
├── models.py        (60 líneas) - Data models, mock database, helpers
├── services.py      (330 líneas) - Business logic (Telegram API, QR generation)
├── ui_widgets.py    (65 líneas) - Reusable UI components
├── ui_dialogs.py    (300 líneas) - Modal dialogs
└── ui_sections.py   (1,100 líneas) - UI sections and main window
```

**Total: ~1,950 líneas** (vs. 1,705 monolíticas anteriormente)

---

## Descripción de Módulos

### 🎯 main.py
- **Propósito:** Punto de entrada único
- **Responsabilidades:** Cargar config, instanciar app, guardar config al salir
- **Líneas:** 30

### ⚙️ config.py
- **Propósito:** Configuración centralizada
- **Responsabilidades:**
  - Variables de Telegram (token, chat_id)
  - Funciones para cargar/guardar config desde JSON
  - Paleta de colores global (C)
- **Líneas:** 65

### 📊 models.py
- **Propósito:** Modelos de datos y funciones auxiliares
- **Responsabilidades:**
  - Listas mock: PROFESORES, ALUMNOS, MATERIAS, INSCRIPCIONES, SESIONES, ASISTENCIAS
  - Funciones helper: get_alumno(), get_materia(), alumnos_en_materia(), etc.
- **Líneas:** 60

### 🔧 services.py
- **Propósito:** Servicios/lógica de negocio
- **Responsabilidades:**
  - Integración Telegram: telegram_send(), telegram_get_chat_id()
  - Generación QR: generar_imagen_qr(), guardar_qr_png()
  - Utilidades: _get_font() (cross-platform)
- **Líneas:** 330

### 🎨 ui_widgets.py
- **Propósito:** Componentes UI reutilizables
- **Responsabilidades:**
  - card() - Cards con bordes
  - heading(), subtext() - Textos estilizados
  - action_btn() - Botones de acción
  - badge() - Insignias
  - make_treeview() - Tablas personalizadas
- **Líneas:** 65

### 💬 ui_dialogs.py
- **Propósito:** Diálogos modales
- **Responsabilidades:**
  - SesionDialog - Crear nuevas sesiones
  - AlumnoDialog - Registrar alumnos
  - QRViewer - Visualizar/guardar QR
- **Líneas:** 300

### 📺 ui_sections.py
- **Propósito:** Toda la lógica de UI principal
- **Responsabilidades:**
  - AsistQRApp - Ventana principal, navegación sidebar
  - 7 secciones: Dashboard, PaseLista, CamaraQR, Alumnos, RegistroQR, Materias, Reportes
- **Líneas:** 1,100

---

## Flujo de Importaciones

```
main.py
  ├─ config.py (configuración)
  ├─ ui_sections.py
  │  ├─ config.py (colores)
  │  ├─ ui_widgets.py (componentes)
  │  ├─ ui_dialogs.py
  │  │  ├─ config.py
  │  │  ├─ ui_widgets.py
  │  │  ├─ models.py
  │  │  ├─ services.py (QR)
  │  ├─ models.py (datos)
  │  └─ services.py (Telegram, QR, OpenCV)
```

---

## Ventajas de la Arquitectura Modular

✅ **Separación de responsabilidades:** Cada módulo tiene un propósito claro  
✅ **Mantenibilidad:** Fácil encontrar y modificar funcionalidad específica  
✅ **Testabilidad:** Cada módulo puede testearse independientemente  
✅ **Escalabilidad:** Fácil agregar nuevas secciones o servicios  
✅ **Reutilización:** Widgets y servicios se reutilizan sin duplicación  
✅ **Colaboración:** Múltiples desarrolladores pueden trabajar en paralelo  

---

## Futuro: Refactorización Recomendada

Si el proyecto crece, considerar esta estructura:

```
asistqr/
├── main.py
├── config/
│  ├── __init__.py
│  ├── settings.py          # Config variables
│  └── colors.py            # Paleta de colores
├── models/
│  ├── __init__.py
│  ├── student.py           # Clase Student
│  ├── teacher.py           # Clase Teacher
│  └── attendance.py        # Clase Attendance
├── services/
│  ├── __init__.py
│  ├── telegram_service.py
│  ├── qr_service.py
│  └── camera_service.py
├── ui/
│  ├── __init__.py
│  ├── app.py               # Main window
│  ├── widgets.py
│  ├── dialogs.py
│  └── sections/
│      ├── __init__.py
│      ├── dashboard.py
│      ├── attendance.py
│      ├── students.py
│      └── ...
└── tests/
   ├── test_models.py
   ├── test_services.py
   └── test_ui.py
```

---

## Cómo Contribuir

1. **Crear nueva sección:** Agregar a ui_sections.py
2. **Crear nuevo servicio:** Extender services.py o crear module_service.py
3. **Nuevo modelo de dato:** Extender models.py o crear models_custom.py
4. **Nuevos widgets:** Extender ui_widgets.py

---

**Última actualización:** 3 de junio de 2026  
**Versión:** 2.0 (Modular)
