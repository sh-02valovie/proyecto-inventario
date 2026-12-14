PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS tipo (
    tipoid INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS cliente (
    clienteid INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT
);

CREATE TABLE IF NOT EXISTS producto (
    codigo INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    cantidad INTEGER NOT NULL DEFAULT 0,
    tipoid INTEGER,
    clienteid INTEGER,
    FOREIGN KEY (tipoid) REFERENCES tipo(tipoid),
    FOREIGN KEY (clienteid) REFERENCES cliente(clienteid)
);

INSERT OR IGNORE INTO tipo (tipoid, nombre) VALUES
    (1, 'Electrónica'),
    (2, 'Alimentos'),
    (3, 'Limpieza');

INSERT OR IGNORE INTO cliente (clienteid, nombre, telefono) VALUES
    (1, 'Bodega Central', '8888-1111'),
    (2, 'Tienda El Sol', '8888-2222');

INSERT OR IGNORE INTO producto (codigo, nombre, cantidad, tipoid, clienteid) VALUES
    (1, 'Teclado USB', 25, 1, 1),
    (2, 'Arroz 5kg', 40, 2, 2),
    (3, 'Jabón líquido', 15, 3, 1);