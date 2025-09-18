SELECT
    c.ip_id,
    i.name,
    c.proveedor1,
    c.interfaz1,
    c.tipo1,
    c.ip1,
    c.trazado1,
    c.proveedor2,
    c.interfaz2,
    c.tipo2,
    c.ip2,
    c.trazado2,
    c.fecha
FROM
    check_internet AS c
JOIN
    ips AS i ON i.id = c.ip_id
WHERE
    i.name NOT IN (
        'Monitoreo GDL',
        'Monitoreo TIJ',
        'Sala Juntas',
        'Sucursal #62',
        'Sucursal #75',
        'Sucursal #103',
        'Optica 101'
    )
    AND (
        c.trazado1 IN ('Verificar', 'Sin Conexion')
        OR c.trazado2 IN ('Verificar', 'Sin Conexion')
    );
