BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "activos" (
	"id"	INTEGER,
	"id_categoria"	INTEGER NOT NULL,
	"id_variante"	INTEGER,
	"nombre"	VARCHAR(120) NOT NULL,
	"serial"	VARCHAR(80) UNIQUE,
	"marca"	VARCHAR(60),
	"modelo"	VARCHAR(80),
	"estado"	TEXT NOT NULL CHECK("estado" IN ('operativo', 'dañado', 'en reparación', 'de baja')),
	"unidad"	VARCHAR(20) NOT NULL,
	"stock_actual"	DECIMAL(10, 2) NOT NULL DEFAULT 0,
	"stock_minimo"	DECIMAL(10, 2) NOT NULL DEFAULT 0,
	"id_ubicacion"	INTEGER NOT NULL,
	"observacion"	VARCHAR(255),
	"activo"	BOOLEAN NOT NULL DEFAULT 1 CHECK("activo" IN (0, 1)),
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
CREATE TABLE IF NOT EXISTS "movimientos" (
	"id"	INTEGER,
	"id_activo"	INTEGER NOT NULL,
	"id_usuario"	INTEGER NOT NULL,
	"tipo"	TEXT NOT NULL CHECK("tipo" IN ('entrada', 'salida', 'ajuste')),
	"cantidad"	DECIMAL(10, 2) NOT NULL,
	"id_proveedor"	INTEGER,
	"nota"	VARCHAR(255),
	"fecha"	DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
	PRIMARY KEY("id" AUTOINCREMENT),
	FOREIGN KEY("id_activo") REFERENCES "activos"("id"),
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
INSERT INTO "activos" VALUES (1,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Falta flecha hacia la derecha, y no tiene serial ni marca',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (2,3,NULL,'Teclado','JCOMBOWIRED03928','Janus','KY-K841 + KY-M582','dañado','unidad',1,0,1,'Las teclas se quedan pegadas, varias',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (3,3,NULL,'Teclado','BEXJL0ALAA051P',NULL,'KBAR211','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (4,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Teclas completamente borradas, fatan varias teclas y el cable esta un poco pelado en la entrada USB',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (5,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Sin tecla de espacio y otras importantes',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (6,3,NULL,'Teclado','BEXJL0ALAA11HZ','HP','KBAR211','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (7,3,NULL,'Teclado','BEXJL0ALAA05BK','HP','KBAR211','operativo','unidad',1,0,1,'Teclas un poco duras pero funcionales',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (8,3,NULL,'Teclado','XP16S9C28318','Genius','GK-100011','dañado','unidad',1,0,1,'Entrada USB dañada',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (9,3,NULL,'Teclado','MO 9320','Genius','Smart KB-100','operativo','unidad',1,0,1,'Teclas un poco sueltas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (10,3,NULL,'Teclado','S/N: 33I96986000534','Genius','KB-117','dañado','unidad',1,0,1,'Cable dañado y le faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (11,3,NULL,'Teclado','36C98610502050','Genius','Smart KB-100','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (12,3,NULL,'Teclado','BEXJL0BCP9665P','HP','SK-2120','operativo','unidad',1,0,1,'Teclas un poco duras pero funcionales',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (13,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Teclas completamente borrosas y cable pelado en ambos extremos',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (14,3,NULL,'Teclado','BEXJL0BCP976VY','HP','SK-2120','operativo','unidad',1,0,1,'Teclas un poco duras pero funcionales',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (15,3,NULL,'Teclado','S7A-118','Genius','GK-100011','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (16,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Le faltan muchas teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (17,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Golpeado en la parte inferior',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (18,3,NULL,'Teclado','BEXJL0ALA660FN','HP','KBAR211','operativo','unidad',1,0,1,'Teclas un poco duras pero funcionales',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (19,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Algunas teclas borrosas, y entrada USB trabada',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (20,3,NULL,'Teclado','UD2J2500027','Genius','Smart KB-100','operativo','unidad',1,0,1,'Le hace falta tecla (<>) y tecla TAB rota',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (21,3,NULL,'Teclado','UD24J2305557','Genius','Smart KB-100','dañado','unidad',1,0,1,'ESC dañado y shift izquierdo trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (22,3,NULL,'Teclado','JCOMBOWIRED02705','Janus','KY-K841 + KY-M582','dañado','unidad',1,0,1,'Cable estallado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (23,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Funciopna pero le faltan mcuhas teclas, otras estan rotas y la mayoria borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (24,3,NULL,'Teclado',NULL,'HP','KU-1469','operativo','unidad',1,0,1,'Teclas un poco duras pero funcionales',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (25,3,NULL,'Teclado','MO-4266','Dell','KB212-B','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (26,3,11,'Teclado inalámbrico',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Le hacen falta pilas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (27,3,NULL,'Teclado','14423869','Lenovo','KU-1601','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (28,3,NULL,'Teclado','S/N: 34E97357002713','Genius','KB-117','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (29,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Funcional pero le hace falta la tecla espacio, y el tab y felchitas estan rotas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (30,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Funcional pero le hacen falta muchas teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (31,3,NULL,'Teclado','S/N: 34E97357002701','Genius','KB-117','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (32,3,NULL,'Teclado',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'Sin cable',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (33,3,NULL,'Teclado',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'Cable estallado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (34,3,NULL,'Teclado',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'USB dañado y le faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (35,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (36,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Algunas teclas borrosas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (37,3,NULL,'Teclado','S7A-024','HP','SK-2880','operativo','unidad',1,0,1,'Entrada morada en vez de USB',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (38,3,NULL,'Teclado','6970139500402','AAA','AAA-1221','operativo','unidad',1,0,1,'Cable un poco pelado en ambos extremos',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (39,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Le hacen falta varias teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (40,3,NULL,'Teclado','S/N: CNP40300GY','HP','PR1101U','operativo','unidad',1,0,1,'Teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (41,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (42,3,NULL,'Teclado',NULL,'Jedel',NULL,'dañado','unidad',1,0,1,'No enciende, dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (43,3,NULL,'Teclado','MO 9289','Genius','Smart KB-100','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (44,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Funcional pero USB trabado, teclas borrosas y faltantes',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (45,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (46,3,NULL,'Teclado','WE3792089570','Genius','K639','dañado','unidad',1,0,1,'No responden teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (47,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Le hcane falta teclas y USB trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (48,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (49,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Le hacen falta teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (50,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Le hacen falta teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (51,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'USB trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (52,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Teclas borrosas y USB trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (53,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Le hace falta tecla shift izquierdo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (54,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Le hacen falta teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (55,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Teclas borrosas y USB trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (56,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Le hacen falta teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (57,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (58,3,NULL,'Teclado',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'USB dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (59,3,NULL,'Teclado','S/N: XP18S2115516','Genius','KB-128','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (60,3,NULL,'Teclado',NULL,'Genius','GK-150002','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (61,3,NULL,'Teclado',NULL,'Startec',NULL,'operativo','unidad',1,0,1,'Teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (62,3,NULL,'Teclado','S93 P6-018-','Seisa',NULL,'operativo','unidad',1,0,1,'Teclas borrosas y faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (63,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Falta tecla TAB',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (64,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Faltan teclas y teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (65,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas borrosas y faltan teclas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (66,3,NULL,'Teclado',NULL,NULL,NULL,'dañado','unidad',1,0,1,'No lo reconoce ningun pc',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (67,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Teckas borrosas y faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (68,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas borrosas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (69,3,NULL,'Teclado','BEXJL0ALAA03CQ','HP','KBAR211','operativo','unidad',1,0,1,'Teclas duras pero funcional',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (70,3,NULL,'Teclado','BEXJL0ALA671F7','HP','KBAR211','operativo','unidad',1,0,1,'Teclas duras pero funcional',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (71,3,NULL,'Teclado','BEXJL0ALAA11GM','HP','KBAR211','operativo','unidad',1,0,1,'Teclas duras pero funcional',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (72,3,NULL,'Teclado','BEXJL0BVBA60VR','HP','KU-1469','operativo','unidad',1,0,1,'Falta tecla',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (73,3,NULL,'Teclado','BDMHE0C5Y7U25E','HP','KU-1156','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (74,3,NULL,'Teclado','BDMHE0C5Y6V2DR','HP','KU-1156','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (75,3,NULL,'Teclado','BEXJLOALAA03GE','HP','KBAR211','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (76,3,NULL,'Teclado','CN-0F9D93-73826','Dell','DP / N 0F9D93','dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (77,3,NULL,'Teclado','CN-04G481-71616','Dell','DP / N 04G481','operativo','unidad',1,0,1,'Teclas dibujadas a mano',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (78,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas borras y faltan teclas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (79,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas hundidas y borrosas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (80,3,NULL,'Teclado',NULL,NULL,NULL,'dañado','unidad',1,0,1,'USB estallado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (81,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Teclas borradasy cable pelado en ambos extremos',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (82,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas borrosas y faltantes · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (83,3,NULL,'Teclado','1S41A53120861636C','Lenovo','KU-0225','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (84,3,NULL,'Teclado',NULL,'Seisa','K-870','dañado','unidad',1,0,1,'Cable cortado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (85,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (86,3,NULL,'Teclado',NULL,'Seisa','K-870','dañado','unidad',1,0,1,'No responde nada',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (87,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (88,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (89,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Faltan teclas y esta golpeado en la parte superior',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (90,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Teclas mal acomodadas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (91,3,NULL,'Teclado',NULL,NULL,NULL,'dañado','unidad',1,0,1,'Fallan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (92,3,NULL,'Teclado',NULL,NULL,NULL,'dañado','unidad',1,0,1,'No responden teclas y tiene teclas hundidas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (93,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Le hacen falta teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (94,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Funciona pero le hacen falta muchas teclas y tiene varias que no estan en su lugar',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (95,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Funciona pero le hacen falta muchas teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (96,3,NULL,'Teclado',NULL,'Seisa','K-870','operativo','unidad',1,0,1,'Faltan teclas y teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (97,3,NULL,'Teclado',NULL,'Seisa','K-871','operativo','unidad',1,0,1,'Faltan teclas y teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (98,3,NULL,'Teclado',NULL,'Seisa','K-872','operativo','unidad',1,0,1,'Faltan teclas y teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (99,3,NULL,'Teclado','BDMHE0C5Y7U4ZY','HP','KU-1156','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (100,3,10,'Combo teclado y mouse alámbrico',NULL,'Genius','KM-100SE','operativo','unidad',14,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (101,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (102,4,NULL,'Mouse',NULL,'HP','SM-2022','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (103,4,NULL,'Mouse','345130','IBM','MO28UO','operativo','unidad',1,0,1,'Cable dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (104,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (105,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (106,4,NULL,'Mouse',NULL,'Microsoft','Wheel Mouse Optical USB and Optical','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (107,4,NULL,'Mouse',NULL,'Genius','MN:DX-180E','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (108,4,NULL,'Mouse','44T 9081',NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (109,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (110,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (111,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (112,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (113,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (114,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (115,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (116,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (117,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (118,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (119,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (120,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (121,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (122,4,NULL,'Mouse',NULL,'HP','MOFYOU','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (123,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (124,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'Sensor dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (125,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'Sensor dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (126,4,NULL,'Mouse',NULL,'Jedel',NULL,'dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (127,4,NULL,'Mouse','GN0HXVFPLO3007BBOCSQ','Dell',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (128,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (129,4,NULL,'Mouse',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (130,4,NULL,'Mouse',NULL,'Lenovo','EMS-537A','dañado','unidad',1,0,1,'Cable dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (131,4,NULL,'Mouse',NULL,'Startec',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (132,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'Scroll dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (133,4,NULL,'Mouse',NULL,'Janus','KY-M582','dañado','unidad',1,0,1,'USB dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (134,4,NULL,'Mouse',NULL,'Lenovo','MSU-115','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (135,4,NULL,'Mouse',NULL,'Jedel',NULL,'dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (136,4,NULL,'Mouse',NULL,'Genius','DX-160','dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (137,4,NULL,'Mouse',NULL,'Lenovo',NULL,'dañado','unidad',1,0,1,'Carcaza click derecho dañada',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (138,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (139,4,NULL,'Mouse',NULL,'Lenovo','M-00025-0','dañado','unidad',1,0,1,'Click derecho dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (140,4,NULL,'Mouse',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'Scroll dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (141,4,NULL,'Mouse',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (142,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (143,4,NULL,'Mouse','7CH52731F2','HP','HSA-A016M','dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (144,4,NULL,'Mouse',NULL,'Genius','DX-120','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (145,4,NULL,'Mouse',NULL,'HP','SM-2022','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (146,4,NULL,'Mouse',NULL,NULL,NULL,'dañado','unidad',1,0,1,'USB dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (147,4,NULL,'Mouse',NULL,'HP','SM-2022','dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (148,4,NULL,'Mouse',NULL,'Genérico','Genérico','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (149,4,NULL,'Mouse',NULL,'Logi','U0051','dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (150,4,NULL,'Mouse',NULL,'Genius','DX-120','dañado','unidad',1,0,1,'Sensor dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (151,4,NULL,'Mouse',NULL,'Janus','KY-M582','dañado','unidad',1,0,1,'USB dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (152,4,NULL,'Mouse',NULL,NULL,NULL,'dañado','unidad',1,0,1,'Click derecho dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (153,4,NULL,'Mouse',NULL,NULL,NULL,'dañado','unidad',1,0,1,'Scroll dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (154,4,NULL,'Mouse',NULL,'HP','SM-2022','dañado','unidad',1,0,1,'Click derecho dañado, sensor y scroll',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (155,4,NULL,'Mouse',NULL,'Startec',NULL,'dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (156,4,NULL,'Mouse',NULL,'Seisa',NULL,'dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (157,4,NULL,'Mouse',NULL,'HP','SM-2022','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (158,4,NULL,'Mouse',NULL,'Genius','DX-120','dañado','unidad',1,0,1,'Scroll dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (159,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','dañado','unidad',1,0,1,'No funciona',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (160,4,NULL,'Mouse',NULL,'Genius','DX-120','dañado','unidad',1,0,1,'Cable dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (161,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (162,4,NULL,'Mouse',NULL,'XUE','TM320','dañado','unidad',1,0,1,'Click izquierdo dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (163,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (164,4,NULL,'Mouse','44Z 5395','Lenovo','MO28UOL','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (165,4,NULL,'Mouse',NULL,'Jertech',NULL,'dañado','unidad',1,0,1,'Cable dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (166,4,NULL,'Mouse','5D087','Lenovo','MSU1175','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (167,4,NULL,'Mouse','4E025C4034B','Lenovo','MSU175','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (168,4,NULL,'Mouse',NULL,NULL,'MOANUOA','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (169,4,NULL,'Mouse',NULL,'Dell','MS-111P','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (170,4,NULL,'Mouse',NULL,'Startec','Genérico','dañado','unidad',1,0,1,'Cable dañado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (171,4,NULL,'Mouse',NULL,'Lenovo','M-U0025-0','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (172,4,NULL,'Mouse',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (173,4,NULL,'Mouse',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (174,4,NULL,'Mouse',NULL,'HP','HSA-A016M','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (175,11,NULL,'Soporte de monitor',NULL,NULL,NULL,'operativo','unidad',34,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (176,8,4,'Cable de video VGA a DisplayPort',NULL,'XUE','1.8M 1080P 1920X1200','operativo','unidad',17,0,1,'Nuevo · Ref. de etiqueta CAB-DPV-0952',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (177,8,2,'Cable de video HDMI',NULL,'XUE','v1.4 1080p 1.8M 28AWG OD 7.0MM','operativo','unidad',17,0,1,'Nuevo · Ref. de etiqueta CAB-HXU-0184',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (178,8,2,'Cable de video HDMI',NULL,NULL,NULL,'operativo','unidad',11,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (179,8,6,'Cable de video DisplayPort a HDMI',NULL,'Q INGLER','6 Feet 2- Pack','operativo','unidad',6,0,1,'Nuevo · Ref. de etiqueta X003EU1E1D',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (180,8,6,'Cable de video DisplayPort a HDMI',NULL,'Anbear',NULL,'operativo','unidad',23,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (181,8,1,'Cable de video VGA a VGA',NULL,NULL,NULL,'operativo','unidad',46,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (182,8,14,'Cable de video HDMI a mini HDMI',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (183,7,NULL,'Cable de poder',NULL,'Nicols','Genérico','operativo','unidad',140,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (184,7,NULL,'Cable de poder',NULL,NULL,'Genérico','operativo','unidad',54,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (185,9,9,'Cable de red ponchado',NULL,NULL,NULL,'operativo','unidad',40,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (186,10,NULL,'Cable de red largo',NULL,NULL,NULL,'operativo','unidad',12,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (187,13,NULL,'Espiral plástico',NULL,'Adler','3/4 19MM Negro 10MTS','operativo','unidad',5,0,1,'Nuevo · Ref. de etiqueta 3 131 650 615 171',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (188,19,NULL,'Cartucho de tóner',NULL,'HP','HP LaserJet Enterprise M507, MFP M528','operativo','unidad',2,0,1,'Nuevo · Ref. de etiqueta 192018046658',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (189,16,NULL,'Sopladora','85911 40885','Stanley','STPT600 -B3 120V 60Hz','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (190,17,NULL,'Mousepad',NULL,NULL,NULL,'operativo','unidad',251,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (191,17,NULL,'Mousepad',NULL,NULL,NULL,'operativo','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (192,12,NULL,'Convertidor VGA a HDMI',NULL,NULL,NULL,'dañado','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (193,3,NULL,'Teclado','BDMHE0CCP8NN5B','HP','SK-2025','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (194,3,NULL,'Teclado','BDMHE0CCP8FOXV','HP','SK-2026','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (195,3,NULL,'Teclado',NULL,'Seisa',NULL,'dañado','unidad',1,0,1,'USB dañado (Se desconecta solo)',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (196,3,NULL,'Teclado',NULL,'XUE','TM320','dañado','unidad',1,0,1,'Tecla enter dañada, adicional teclas borrosas · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (197,3,NULL,'Teclado','TEC-UXU-0987','XUE','TM321','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (198,3,NULL,'Teclado',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Faltan teclas y teclas borrosas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (199,12,NULL,'Convertidor VGA a DisplayPort',NULL,'XUE',NULL,'dañado','unidad',7,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (200,3,NULL,'Teclado','BDMHE0CCP8NN6C','HP','SK-2025','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (201,7,NULL,'Cable de poder',NULL,NULL,NULL,'dañado','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (202,3,NULL,'Teclado',NULL,'Esenses',NULL,'operativo','unidad',1,0,1,'Faltan teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (203,12,NULL,'Convertidor VGA a HDMI',NULL,'XUE',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (204,8,3,'Cable de video DisplayPort a DisplayPort',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (205,8,5,'Cable de video VGA a HDMI',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (206,8,6,'Cable de video DisplayPort a HDMI',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (207,4,NULL,'Mouse',NULL,'XUE','TM320','dañado','unidad',1,0,1,'Sin cable · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (208,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (209,4,NULL,'Mouse',NULL,'Unitec','Mini Mouse 015U','operativo','unidad',1,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (210,3,NULL,'Teclado','BEXJL0ALAA11OD','HP','KBAR211','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (211,3,NULL,'Teclado',NULL,'Jedel',NULL,'operativo','unidad',1,0,1,'Teclas borrosas y USB trabado',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (212,4,NULL,'Mouse',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (213,18,17,'Escáner de códigos de barra',NULL,'Jaltech Pos',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (214,3,NULL,'Teclado','BDMHE0CHH7Y5LH','HP','KB57211','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (215,16,NULL,'Multímetro','6935750589106','Uni-T','UT890C / UT890D+','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (216,3,NULL,'Teclado',NULL,'Lenovo',NULL,'operativo','unidad',1,0,1,'Le hace falta tecla (F8)',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (217,16,NULL,'Set de puntas de impacto','7807999760525','Uberman','Set de puntas de impacto 35U','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (218,3,NULL,'Teclado',NULL,'XUE','TM320','operativo','unidad',1,0,1,'Teclas borrosas, y tecla hundida (T), pero funcional · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (219,16,NULL,'Tester de cables de red RJ45/RJ11',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (220,3,NULL,'Teclado','JCOMBOWIRED02695','Janus','KY-K841 + KY-M582','operativo','unidad',1,0,1,'Le hace falta tecla TAB',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (221,3,NULL,'Teclado','ML-3204','Compumax','ML-3204+ML-383','dañado','unidad',1,0,1,'Prende pero no responden las teclas',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (222,16,NULL,'Bolsa de conector de red RJ45',NULL,NULL,'SKULCC-CAT6X100','operativo','bolsa',2,0,1,'Ref. de etiqueta LUBD25897',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (223,3,NULL,'Teclado','JCOMBOWIRED02703','Janus','KY-K841 + KY-M582','operativo','unidad',1,0,1,'Teclas duras pero funcional',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (224,3,NULL,'Teclado','BEXJL0B5YA2370','HP','KU-1469','operativo','unidad',1,0,1,'Falta tecla Ctrl izquierdo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (225,16,NULL,'Caja organizadora de conectores',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (226,16,NULL,'Estuche kit',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (227,16,NULL,'Limpiador de contactos',NULL,'Squirk','SKA04','operativo','unidad',3,0,1,'Ref. de etiqueta 7506487808618',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (228,16,NULL,'Aire comprimido','8009971501006','GIGA630','ETR-1320G','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (229,16,NULL,'Limpiador de contactos','4501826481029','Bulldog','BLP002','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (230,16,NULL,'Limpiador electrónico','7707309661255','Phinnix','FNX 125','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (231,18,16,'Audífonos de agentes',NULL,NULL,NULL,'operativo','unidad',7,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (232,16,NULL,'Juego de destornilladores',NULL,'Stanley','Stmt66672-B40','operativo','juego',2,0,1,'A un kit le falta destornillador PH1 X4'''' PH1 X100mm · Ref. de etiqueta 888317001725',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (233,16,NULL,'Destornillador con varias puntas',NULL,'XR TOOLS',NULL,'operativo','unidad',4,0,1,'Ref. de etiqueta 2221525',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (234,15,NULL,'Pilas',NULL,'JHF','CR2032 Lithinum 3V','operativo','unidad',7,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (235,15,NULL,'Pasta térmica',NULL,NULL,'HY510','operativo','unidad',3,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (236,15,NULL,'Pilas',NULL,'KTS','Lithium Batery CR2032','operativo','unidad',10,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (237,15,NULL,'Pilas',NULL,'MITSUBISHI ELECTRIC','CR2032E Lithnium 3V','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (238,15,NULL,'Pilas',NULL,'Newsun','CR2032 3V','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (239,15,NULL,'Pilas',NULL,'DBV','CR2032 3V','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (240,15,NULL,'Pilas',NULL,'Panasonic','CR2032 3V','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (241,15,NULL,'Pilas',NULL,'Tronex','CR2032 3V','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (242,20,NULL,'Cosos azules para circuitos',NULL,NULL,NULL,'operativo','unidad',32,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (243,16,NULL,'Cinta roja GroupCos',NULL,'GroupCos',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (244,16,NULL,'Cinta de enmascarar','7707002042733','Startape','48mm X 100mt + 24mm x40mt','operativo','unidad',1,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (245,3,NULL,'Teclado','WE9992052152','Genius','K639','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (246,3,NULL,'Teclado','YB45C1U13234','Genius','GK-70006/U','dañado','unidad',1,0,1,'No enciende',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (247,16,NULL,'Destornilladores estrella',NULL,NULL,NULL,'operativo','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (248,16,NULL,'Destornilladores planos',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (249,3,NULL,'Teclado',NULL,'XUE','TM320','dañado','unidad',1,0,1,'No enciende · Ref. de etiqueta TEC-UXU-0986',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (250,12,NULL,'Cable de red USB a RJ45',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (251,16,NULL,'Pasacables de metal','6931598244689','UYUSTOOLS','30m #70 acero 35-40 dureza','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (252,16,NULL,'Mini escoba para limpiar',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (253,8,2,'Cable HDMI de varios metros',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (254,20,NULL,'Control de aire acondicionado',NULL,'Star Light',NULL,'operativo','unidad',10,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (255,20,NULL,'Control de aire acondicionado',NULL,'Genérico',NULL,'operativo','unidad',3,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (256,20,NULL,'Control de aire acondicionado',NULL,'Ecoturb',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (257,12,NULL,'Convertidor USB 2.0 a LAN RJ45',NULL,'XUE','CH9152','operativo','unidad',3,0,1,'Nuevo · Ref. de etiqueta CNV-ULX-1154',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (258,8,12,'Cable HDMI a 2 entradas HDMI',NULL,NULL,NULL,'operativo','unidad',3,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (259,14,NULL,'Bolsa de amarres',NULL,'BestValue','12''''/ 300mm y 6'''' /150mm','operativo','bolsa',2,0,1,'Nuevo · Ref. de etiqueta 7453001134138',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (260,5,NULL,'Portátil',NULL,'Dell',NULL,'operativo','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (261,5,NULL,'Portátil',NULL,'Lenovo',NULL,'operativo','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (262,5,NULL,'Portátil',NULL,'Lenovo','ThinkPad','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (263,16,NULL,'Taladro',NULL,'DeWALT','DCB107','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (264,18,18,'Video cámara',NULL,'MEGA','365218BK','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (265,8,5,'Cable de video VGA a HDMI',NULL,NULL,NULL,'dañado','unidad',3,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (266,16,NULL,'Guantes industriales',NULL,'TACTIX','Size 10/XL 4121X','operativo','unidad',2,0,1,'Ref. de etiqueta 490044',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (267,16,NULL,'Guantes industriales',NULL,'GG','Size M GG215M','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (268,20,NULL,'Control de televisor',NULL,'Challenger','GOOGLETV KG','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (269,16,NULL,'Cautín',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (270,16,NULL,'Rollos de estaño',NULL,NULL,NULL,'operativo','rollo',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (271,20,NULL,'Resistencias',NULL,NULL,NULL,'operativo','unidad',15,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (272,16,NULL,'Cinta aislante',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (273,16,NULL,'Rollo de mecha para soltar',NULL,NULL,NULL,'operativo','rollo',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (274,4,NULL,'Mouse',NULL,'PrTrust','21508','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (275,16,NULL,'Cinta doble faz',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (276,20,NULL,'Resorte',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (277,16,NULL,'Tijeras',NULL,'Stainless Steel',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (278,20,NULL,'Tapón para hueco de los cables en la mesa',NULL,NULL,NULL,'operativo','unidad',6,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (279,20,NULL,'Tapas de los tapones',NULL,NULL,NULL,'operativo','unidad',14,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (280,6,NULL,'Cargadores de portátil',NULL,NULL,NULL,'operativo','unidad',12,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (281,15,NULL,'Memoria RAM 8 GB DDR3',NULL,NULL,NULL,'operativo','unidad',11,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (282,20,NULL,'Portacarnets',NULL,NULL,NULL,'operativo','unidad',66,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (283,15,NULL,'Memoria RAM 8 GB DDR3',NULL,'HP',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (284,15,NULL,'Memoria RAM 4 GB DDR3',NULL,'Kingston',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (285,15,NULL,'Memoria RAM 4 GB DDR3',NULL,'Patriot',NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (286,15,NULL,'Memoria RAM 4 GB DDR3',NULL,'Samsung',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (287,9,15,'Patch cord de fibra óptica OM3 LC-LC dúplex',NULL,'WEB Together','3,5FT LC/UPC-LC/UPC OM3 Aqua 2mm Duplex PVC','operativo','unidad',11,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (288,15,NULL,'Memoria de almacenamiento 256 GB',NULL,NULL,NULL,'operativo','unidad',9,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (289,15,NULL,'Unidad de estado sólido 6 GB',NULL,NULL,NULL,'operativo','unidad',7,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (290,8,13,'Cable de video HDMI a micro HDMI','BSOP16336','CABLE','7704768002346','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (291,20,NULL,'Control de televisor',NULL,'Kalley',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (292,15,NULL,'Unidad de estado sólido 256 GB',NULL,NULL,NULL,'operativo','unidad',6,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (293,2,NULL,'Monitor','MO 19402','Lenovo','D186wA','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (294,15,NULL,'Unidad de estado sólido 500 GB',NULL,'Seagate',NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (295,2,NULL,'Monitor','MO 16887','Planar','PLL2210W','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (296,2,NULL,'Monitor','MO 214725','Dell','P1911t','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (297,15,NULL,'Disco duro mecánico HDD 500 GB',NULL,NULL,NULL,'operativo','unidad',18,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (298,2,NULL,'Monitor','MO 215654','HP','HP HQ-TRE, 71004','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (299,2,NULL,'Monitor','MO 15369','NEC','LCD1970NX-1(U)','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (300,2,NULL,'Monitor','MO 213336','Dell','P1911t','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (301,2,NULL,'Monitor','MO 217598','Dell','E1910Hc','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (302,8,4,'Cable de video VGA a DisplayPort',NULL,NULL,NULL,'operativo','unidad',6,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (303,8,4,'Cable de video DisplayPort a VGA',NULL,'XUE',NULL,'dañado','unidad',63,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (304,8,1,'Cable de video VGA a VGA',NULL,NULL,NULL,'dañado','unidad',37,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (305,8,1,'Cable de video VGA a VGA',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Nuevo',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (306,9,9,'Cable de red ponchado',NULL,NULL,NULL,'dañado','unidad',9,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (307,2,NULL,'Monitor','MO 216571','BenQ','GL2050-BA','dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (308,15,NULL,'Disco duro mecánico HDD 250 GB',NULL,NULL,NULL,'operativo','unidad',6,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (309,15,NULL,'Disco duro mecánico HDD 320 GB',NULL,NULL,NULL,'operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (310,2,NULL,'Monitor',NULL,'Dell','E1911f','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (311,2,NULL,'Monitor','MO 221334','HP','S1933','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (312,2,NULL,'Monitor','MO 216652','BenQ','GL2055A','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (313,2,NULL,'Monitor','MO16026','HP','LE1711','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (314,15,NULL,'Procesador de computador',NULL,'Intel','Core i5-8400 2.80GHZ','operativo','unidad',4,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (315,15,NULL,'Procesador de computador',NULL,'Intel','Core i5-6500 3.80GHZ','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (316,15,NULL,'Procesador de computador',NULL,'Intel','Core i7-7700 3.60GHZ','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (317,1,NULL,'Torre',NULL,'Lenovo','ThinkCentre','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (318,1,NULL,'Torre',NULL,'Lenovo','Intel core i5 8tava generacion','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (319,1,NULL,'Torre',NULL,'HP',NULL,'dañado','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (320,1,NULL,'Torre',NULL,'Dell','Intel Core i7','dañado','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (321,1,NULL,'Torre',NULL,'Dell','Intel Core i5','dañado','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (322,1,NULL,'Torre',NULL,'Dell','Intel Core i5 V Pro','dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (323,1,NULL,'Torre',NULL,'HP','Intel Core i5 V Pro','dañado','unidad',3,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (324,1,NULL,'Torre',NULL,'HP','AMD A10','dañado','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (325,1,NULL,'Torre',NULL,'HP','Intel Core i5 8tava GEN','dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (326,1,NULL,'Torre',NULL,'HP','Intel core i7','operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (327,1,NULL,'Torre',NULL,NULL,NULL,'operativo','unidad',1,0,1,'Tiene una cinta con un 42',1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (328,1,NULL,'Torre','MO 215757',NULL,NULL,'dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (329,1,NULL,'Torre','MO 215775',NULL,NULL,'dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (330,1,NULL,'Torre','MO 215745',NULL,'intel core i5','dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (331,1,NULL,'Torre','MO 215778',NULL,NULL,'dañado','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (332,2,NULL,'Monitor','MO 215184','HP','L1908wm','operativo','unidad',1,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (333,20,NULL,'Carcasas de mouse',NULL,NULL,NULL,'operativo','unidad',49,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (334,20,NULL,'Partes de mouse',NULL,NULL,NULL,'operativo','unidad',22,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (335,16,NULL,'Pelacables rotativo',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (336,16,NULL,'Pelacables para cable UTP',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (337,16,NULL,'Alicate ponchador RJ45/RJ11',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
INSERT INTO "activos" VALUES (338,16,NULL,'Ponchadora de impacto tipo Krone KD-1',NULL,NULL,NULL,'operativo','unidad',2,0,1,NULL,1,'2026-12-04 13:50:36');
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
INSERT INTO "categorias" VALUES (18,'Hardware','unidad',1);
INSERT INTO "categorias" VALUES (19,'Impresora','cantidad',1);
INSERT INTO "categorias" VALUES (20,'Varios','cantidad',1);
INSERT INTO "ubicaciones" VALUES (1,'Almacén Conecta Calle 80');
INSERT INTO "variantes" VALUES (1,8,'VGA');
INSERT INTO "variantes" VALUES (2,8,'HDMI');
INSERT INTO "variantes" VALUES (3,8,'DisplayPort');
INSERT INTO "variantes" VALUES (4,8,'DisplayPort - VGA');
INSERT INTO "variantes" VALUES (5,8,'HDMI - VGA');
INSERT INTO "variantes" VALUES (6,8,'DisplayPort - HDMI');
INSERT INTO "variantes" VALUES (7,7,'Torre');
INSERT INTO "variantes" VALUES (8,7,'Monitor');
INSERT INTO "variantes" VALUES (9,9,'RJ45');
INSERT INTO "variantes" VALUES (10,3,'Combo teclado y mouse');
INSERT INTO "variantes" VALUES (11,3,'Inalámbrico');
INSERT INTO "variantes" VALUES (12,8,'HDMI - 2 HDMI');
INSERT INTO "variantes" VALUES (13,8,'HDMI - Micro HDMI');
INSERT INTO "variantes" VALUES (14,8,'HDMI - Mini HDMI');
INSERT INTO "variantes" VALUES (15,9,'Fibra óptica LC-LC');
INSERT INTO "variantes" VALUES (16,18,'Audífonos de agentes');
INSERT INTO "variantes" VALUES (17,18,'Escáner de códigos de barra');
INSERT INTO "variantes" VALUES (18,18,'Video cámara');
CREATE INDEX IF NOT EXISTS "idx_historial_activos_fecha" ON "historial_activos" (
	"fecha"
);
CREATE INDEX IF NOT EXISTS "idx_movimientos_fecha" ON "movimientos" (
	"fecha"
);
COMMIT;
