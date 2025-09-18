SELECT
    proveedor_primario,
    cuenta_primario,
    Instalacion_primario,
    proveedor_secundario,
    cuenta_secundario,
    Instalacion_secundario,
    direccion,
    colonia,
    ciudad,
    estado
FROM
    proveedores_internet
WHERE
    sucursal_id = %s;
