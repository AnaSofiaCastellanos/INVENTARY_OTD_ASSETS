BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "activos" (
	"id"	INTEGER,
	"id_categoria"	INTEGER NOT NULL,
	"id_variante"	INTEGER,
	"serial"	VARCHAR(80) UNIQUE,
	"marca"	VARCHAR(60),
	"modelo"	VARCHAR(80),
	"estado"	TEXT NOT NULL CHECK("estado" IN ('operativo', 'dañado', 'en reparación', 'de baja')),
	"id_ubicacion"	INTEGER NOT NULL,
	"observacion"	VARCHAR(255),
	"creado_en"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_categoria") REFERENCES "categorias"("id"),
	FOREIGN KEY("id_ubicacion") REFERENCES "ubicaciones"("id"),
	FOREIGN KEY("id_variante") REFERENCES "variantes"("id")
);
CREATE TABLE IF NOT EXISTS "categorias" (
	"id"	INTEGER,
	"nombre"	VARCHAR(80) NOT NULL UNIQUE,
	"control"	TEXT NOT NULL CHECK("control" IN ('unidad', 'cantidad')),
	"activa"	BOOLEAN NOT NULL DEFAULT 1 CHECK("activa" IN (0, 1)),
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "detalle_computo" (
	"id_activo"	INTEGER,
	"procesador"	VARCHAR(80) NOT NULL,
	"ram_gb"	SMALLINT NOT NULL,
	"tipo_disco"	TEXT NOT NULL CHECK("tipo_disco" IN ('HDD', 'SSD', 'NVMe')),
	"almacenamiento_gb"	INTEGER NOT NULL,
	"serial_disco"	VARCHAR(80),
	PRIMARY KEY("id_activo"),
	FOREIGN KEY("id_activo") REFERENCES "activos"("id")
);
CREATE TABLE IF NOT EXISTS "historial_activos" (
	"id"	INTEGER,
	"id_activo"	INTEGER NOT NULL,
	"id_usuario"	INTEGER NOT NULL,
	"id_ubicacion"	INTEGER NOT NULL,
	"estado"	TEXT NOT NULL CHECK("estado" IN ('operativo', 'dañado', 'en reparación', 'de baja')),
	"nota"	VARCHAR(255),
	"fecha"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_activo") REFERENCES "activos"("id"),
	FOREIGN KEY("id_ubicacion") REFERENCES "ubicaciones"("id"),
	FOREIGN KEY("id_usuario") REFERENCES "usuarios"("id")
);
CREATE TABLE IF NOT EXISTS "logs" (
	"id"	INTEGER,
	"id_usuario"	INTEGER NOT NULL,
	"accion"	VARCHAR(50) NOT NULL,
	"tabla"	VARCHAR(50),
	"id_registro"	INTEGER,
	"fecha"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_usuario") REFERENCES "usuarios"("id")
);
CREATE TABLE IF NOT EXISTS "materiales" (
	"id"	INTEGER,
	"id_categoria"	INTEGER NOT NULL,
	"nombre"	VARCHAR(120) NOT NULL UNIQUE,
	"unidad"	VARCHAR(20) NOT NULL,
	"stock_actual"	DECIMAL(10, 2) NOT NULL DEFAULT 0,
	"stock_minimo"	DECIMAL(10, 2) NOT NULL DEFAULT 0,
	"activo"	BOOLEAN NOT NULL DEFAULT 1 CHECK("activo" IN (0, 1)),
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_categoria") REFERENCES "categorias"("id")
);
CREATE TABLE IF NOT EXISTS "movimientos" (
	"id"	INTEGER,
	"id_material"	INTEGER NOT NULL,
	"id_usuario"	INTEGER NOT NULL,
	"tipo"	TEXT NOT NULL CHECK("tipo" IN ('entrada', 'salida', 'ajuste')),
	"cantidad"	DECIMAL(10, 2) NOT NULL,
	"id_proveedor"	INTEGER,
	"nota"	VARCHAR(255),
	"fecha"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_material") REFERENCES "materiales"("id"),
	FOREIGN KEY("id_proveedor") REFERENCES "proveedores"("id"),
	FOREIGN KEY("id_usuario") REFERENCES "usuarios"("id"),
	CHECK(("tipo" = 'ajuste' AND "cantidad" <> 0) OR ("tipo" <> 'ajuste' AND "cantidad" > 0))
);
CREATE TABLE IF NOT EXISTS "proveedores" (
	"id"	INTEGER,
	"nombre"	VARCHAR(120) NOT NULL,
	"telefono"	VARCHAR(30),
	"correo"	VARCHAR(150),
	"activo"	BOOLEAN NOT NULL DEFAULT 1 CHECK("activo" IN (0, 1)),
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "ubicaciones" (
	"id"	INTEGER,
	"nombre"	VARCHAR(80) NOT NULL UNIQUE,
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "usuarios" (
	"id"	INTEGER,
	"nombre"	VARCHAR(100) NOT NULL,
	"correo"	VARCHAR(150) NOT NULL UNIQUE,
	"password_hash"	VARCHAR(255) NOT NULL,
	"rol"	TEXT NOT NULL CHECK("rol" IN ('admin', 'operador')),
	"activo"	BOOLEAN NOT NULL DEFAULT 1 CHECK("activo" IN (0, 1)),
	"creado_en"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS "variantes" (
	"id"	INTEGER,
	"id_categoria"	INTEGER NOT NULL,
	"nombre"	VARCHAR(60) NOT NULL,
	PRIMARY KEY("id" AUTOINCREMENT),
	UNIQUE("id_categoria","nombre"),
	FOREIGN KEY("id_categoria") REFERENCES "categorias"("id")
);
INSERT INTO "categorias" VALUES (1,'Torre','unidad',1);
INSERT INTO "categorias" VALUES (2,'Monitor','unidad',1);
INSERT INTO "categorias" VALUES (3,'Teclado','unidad',1);
INSERT INTO "categorias" VALUES (4,'Mouse','unidad',1);
INSERT INTO "categorias" VALUES (5,'Portátil','unidad',1);
INSERT INTO "categorias" VALUES (6,'Cargador de portátil','unidad',1);
INSERT INTO "categorias" VALUES (7,'Cable de poder','unidad',1);
INSERT INTO "categorias" VALUES (8,'Cable de video','unidad',1);
INSERT INTO "categorias" VALUES (9,'Cable de red','unidad',1);
INSERT INTO "categorias" VALUES (10,'Cable de red largo','cantidad',1);
INSERT INTO "categorias" VALUES (11,'Soporte','cantidad',1);
INSERT INTO "categorias" VALUES (12,'Conversor','cantidad',1);
INSERT INTO "categorias" VALUES (13,'Suncho','cantidad',1);
INSERT INTO "categorias" VALUES (14,'Amarre','cantidad',1);
INSERT INTO "categorias" VALUES (15,'Componente de PC','cantidad',1);
INSERT INTO "categorias" VALUES (16,'Herramienta','cantidad',1);
INSERT INTO "categorias" VALUES (17,'MousePad','cantidad',1);
INSERT INTO "variantes" VALUES (1,8,'VGA');
INSERT INTO "variantes" VALUES (2,8,'HDMI');
INSERT INTO "variantes" VALUES (3,8,'DisplayPort');
INSERT INTO "variantes" VALUES (4,8,'DisplayPort - VGA');
INSERT INTO "variantes" VALUES (5,8,'HDMI - VGA');
INSERT INTO "variantes" VALUES (6,8,'DisplayPort - HDMI');
INSERT INTO "variantes" VALUES (7,7,'Torre');
INSERT INTO "variantes" VALUES (8,7,'Monitor');
INSERT INTO "variantes" VALUES (9,9,'RJ45');
CREATE INDEX IF NOT EXISTS "idx_historial_activos_fecha" ON "historial_activos" (
	"fecha"
);
CREATE INDEX IF NOT EXISTS "idx_movimientos_fecha" ON "movimientos" (
	"fecha"
);
COMMIT;
