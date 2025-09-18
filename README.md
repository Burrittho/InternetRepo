# Sistema de Monitoreo de Internet para Farmacias

## 📋 Descripción

Sistema automatizado para monitorear el estado de las conexiones de internet en sucursales de farmacias. Genera reportes diarios por correo electrónico con información detallada sobre el estado de las conexiones, identificando sucursales sin conexión y aquellas que requieren verificación manual.

## ✨ Características

- **Monitoreo Automatizado**: Consulta automática de la base de datos para obtener el estado actual de las conexiones
- **Clasificación Inteligente**: Separa automáticamente las sucursales en "Sin Conexión" y "A Verificar"
- **Reportes HTML Responsivos**: Genera reportes profesionales en formato HTML optimizados para email
- **Sistema de Persistencia**: Rastrea cambios entre reportes para identificar nuevas incidencias y problemas persistentes
- **Envío Automático por Email**: Distribución automática de reportes a los destinatarios configurados
- **Arquitectura Modular**: Código organizado en módulos independientes para fácil mantenimiento

## 🏗️ Arquitectura del Proyecto

```
Monitor Checkpoint/
├── config/                    # Configuraciones
│   └── database.py           # Configuración de base de datos
├── queries/                  # Consultas SQL
│   └── main_query.sql       # Query principal para obtener datos
├── services/                # Servicios principales
│   ├── data_service.py      # Lógica de comparación de datos
│   ├── email_service.py     # Servicio de envío de emails
│   └── report_service.py    # Generación de reportes HTML
├── storage/                 # Almacenamiento de datos
│   ├── current.json        # Datos actuales (generado)
│   └── previous.json       # Datos anteriores (generado)
├── templates/              # Plantillas HTML
│   ├── report_template.html     # Plantilla original
│   └── report_template_fixed.html # Plantilla con correcciones
├── utils/                  # Utilidades
│   └── helpers.py         # Funciones auxiliares
├── main.py               # Punto de entrada principal
├── requirements.txt      # Dependencias de Python
├── .env.example         # Ejemplo de variables de entorno
├── .gitignore          # Archivos a ignorar en Git
└── README.md           # Este archivo
```

## Funcionamiento

### Flujo de Trabajo

1. **Consulta de Datos**: El sistema consulta la base de datos para obtener el estado actual de todas las sucursales
2. **Clasificación**: Los datos se clasifican automáticamente en:
   - **Sin Conexión**: Sucursales con problemas de conectividad
   - **A Verificar**: Sucursales que requieren validación manual
3. **Comparación**: Se compara con el reporte anterior para identificar:
   - **Nuevas Incidencias**: Problemas que aparecieron desde el último reporte
   - **Persistentes**: Problemas que continúan desde reportes anteriores
4. **Generación de Reporte**: Se crea un reporte HTML responsivo con toda la información
5. **Envío por Email**: El reporte se envía automáticamente a los destinatarios configurados

### Estados de Conexión

- 🔴 **Sin Conexión**: Requiere atención inmediata
- 🟡 **Verificar**: Necesita validación manual
- 🟢 **Conectado**: Funcionando correctamente

### Tags de Persistencia

- **Nueva Incidencia**: Problema detectado por primera vez
- **Persistente**: Problema que continúa desde reportes anteriores

---

**Nota**: Este proyecto está completamente personalizado para una estructura específica de base de datos. Para que funcione correctamente, es necesario conocer previamente el diseño de las tablas, campos y relaciones utilizadas. No es compatible con otras configuraciones sin ajustes adicionales.