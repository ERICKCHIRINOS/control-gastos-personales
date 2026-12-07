DROP DATABASE IF EXISTS gastos_personales;
CREATE DATABASE gastos_personales CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE gastos_personales;

-- Crear tablas

CREATE TABLE tipos_cuenta (
    id_tipo_cuenta INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE cuentas (
    id_cuenta INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    id_tipo_cuenta INT NOT NULL,
    saldo_inicial DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    saldo_actual DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    fecha_creacion DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_cuentas_tipo FOREIGN KEY (id_tipo_cuenta)
        REFERENCES tipos_cuenta(id_tipo_cuenta)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(80) NOT NULL UNIQUE,
    fecha_creacion DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE movimientos (
    id_movimiento INT AUTO_INCREMENT PRIMARY KEY,
    descripcion VARCHAR(200) NOT NULL,
    monto DECIMAL(12,2) NOT NULL,
    tipo ENUM('ingreso', 'egreso') NOT NULL,
    fecha_movimiento DATE NOT NULL,
    fecha_registro DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_cuenta INT NOT NULL,
    id_categoria INT NOT NULL,
    CONSTRAINT chk_monto_positivo CHECK (monto > 0),
    CONSTRAINT fk_mov_cuenta FOREIGN KEY (id_cuenta)
        REFERENCES cuentas(id_cuenta)
        ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_mov_categoria FOREIGN KEY (id_categoria)
        REFERENCES categorias(id_categoria)
        ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE bitacora_actividades (
    id_actividad INT AUTO_INCREMENT PRIMARY KEY,
    id_cuenta INT NULL,
    accion ENUM('CREAR_CUENTA', 'ELIMINAR_CUENTA', 'INGRESO', 'EGRESO', 'EDITAR_MOVIMIENTO', 'ELIMINAR_MOVIMIENTO') NOT NULL,
    detalle VARCHAR(255) NOT NULL,
    monto_afectado DECIMAL(12,2) NOT NULL DEFAULT 0.00,
    saldo_cuenta_resultante DECIMAL(12,2) NULL,
    fecha_actividad DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_bit_cuenta FOREIGN KEY (id_cuenta)
        REFERENCES cuentas(id_cuenta)
        ON DELETE SET NULL ON UPDATE CASCADE
);

-- Crear triggers

DELIMITER //

-- Registra en la bitácora cada cuenta nueva creada con su saldo inicial
CREATE TRIGGER trg_cuentas_after_insert
AFTER INSERT ON cuentas
FOR EACH ROW
BEGIN
    INSERT INTO bitacora_actividades (id_cuenta, accion, detalle, monto_afectado, saldo_cuenta_resultante)
    VALUES (
        NEW.id_cuenta,
        'CREAR_CUENTA',
        CONCAT('Cuenta creada: ', NEW.nombre),
        NEW.saldo_inicial,
        NEW.saldo_actual
    );
END //

-- Registra en la bitácora cuando se elimina una cuenta sin movimientos
CREATE TRIGGER trg_cuentas_after_delete
AFTER DELETE ON cuentas
FOR EACH ROW
BEGIN
    INSERT INTO bitacora_actividades (id_cuenta, accion, detalle, monto_afectado, saldo_cuenta_resultante)
    VALUES (
        NULL,
        'ELIMINAR_CUENTA',
        CONCAT('Cuenta eliminada: ', OLD.nombre),
        OLD.saldo_actual,
        NULL
    );
END //

-- Actualiza el saldo de la cuenta al insertar un movimiento y guarda el evento en bitácora
CREATE TRIGGER trg_movimientos_after_insert
AFTER INSERT ON movimientos
FOR EACH ROW
BEGIN
    DECLARE v_saldo DECIMAL(12,2);

    IF NEW.tipo = 'ingreso' THEN
        UPDATE cuentas SET saldo_actual = saldo_actual + NEW.monto WHERE id_cuenta = NEW.id_cuenta;
    ELSE
        UPDATE cuentas SET saldo_actual = saldo_actual - NEW.monto WHERE id_cuenta = NEW.id_cuenta;
    END IF;

    SELECT saldo_actual INTO v_saldo FROM cuentas WHERE id_cuenta = NEW.id_cuenta;

    INSERT INTO bitacora_actividades (id_cuenta, accion, detalle, monto_afectado, saldo_cuenta_resultante)
    VALUES (
        NEW.id_cuenta,
        IF(NEW.tipo = 'ingreso', 'INGRESO', 'EGRESO'),
        NEW.descripcion,
        NEW.monto,
        v_saldo
    );
END //

-- Revierte el efecto en el saldo si se elimina un movimiento y lo registra en bitácora
CREATE TRIGGER trg_movimientos_after_delete
AFTER DELETE ON movimientos
FOR EACH ROW
BEGIN
    DECLARE v_saldo DECIMAL(12,2);

    IF OLD.tipo = 'ingreso' THEN
        UPDATE cuentas SET saldo_actual = saldo_actual - OLD.monto WHERE id_cuenta = OLD.id_cuenta;
    ELSE
        UPDATE cuentas SET saldo_actual = saldo_actual + OLD.monto WHERE id_cuenta = OLD.id_cuenta;
    END IF;

    SELECT saldo_actual INTO v_saldo FROM cuentas WHERE id_cuenta = OLD.id_cuenta;

    INSERT INTO bitacora_actividades (id_cuenta, accion, detalle, monto_afectado, saldo_cuenta_resultante)
    VALUES (
        OLD.id_cuenta,
        'ELIMINAR_MOVIMIENTO',
        CONCAT('Movimiento eliminado (', OLD.tipo, '): ', OLD.descripcion),
        OLD.monto,
        v_saldo
    );
END //

-- Recalcula saldos al editar monto, tipo o cuenta de un movimiento y lo registra en bitácora
CREATE TRIGGER trg_movimientos_after_update
AFTER UPDATE ON movimientos
FOR EACH ROW
BEGIN
    DECLARE v_saldo DECIMAL(12,2);

    IF OLD.tipo = 'ingreso' THEN
        UPDATE cuentas SET saldo_actual = saldo_actual - OLD.monto WHERE id_cuenta = OLD.id_cuenta;
    ELSE
        UPDATE cuentas SET saldo_actual = saldo_actual + OLD.monto WHERE id_cuenta = OLD.id_cuenta;
    END IF;

    IF NEW.tipo = 'ingreso' THEN
        UPDATE cuentas SET saldo_actual = saldo_actual + NEW.monto WHERE id_cuenta = NEW.id_cuenta;
    ELSE
        UPDATE cuentas SET saldo_actual = saldo_actual - NEW.monto WHERE id_cuenta = NEW.id_cuenta;
    END IF;

    SELECT saldo_actual INTO v_saldo FROM cuentas WHERE id_cuenta = NEW.id_cuenta;

    INSERT INTO bitacora_actividades (id_cuenta, accion, detalle, monto_afectado, saldo_cuenta_resultante)
    VALUES (
        NEW.id_cuenta,
        'EDITAR_MOVIMIENTO',
        CONCAT('Movimiento editado (', NEW.tipo, '): ', NEW.descripcion),
        NEW.monto,
        v_saldo
    );
END //

DELIMITER ;

-- Crear vistas
CREATE VIEW vw_historial_movimientos AS
SELECT
    m.id_movimiento,
    m.fecha_movimiento,
    m.fecha_registro,
    m.tipo,
    m.descripcion,
    m.monto,
    cat.id_categoria,
    cat.nombre AS categoria,
    c.id_cuenta,
    c.nombre AS cuenta,
    tc.nombre AS tipo_cuenta
FROM movimientos m
INNER JOIN categorias cat ON m.id_categoria = cat.id_categoria
INNER JOIN cuentas c ON m.id_cuenta = c.id_cuenta
INNER JOIN tipos_cuenta tc ON c.id_tipo_cuenta = tc.id_tipo_cuenta;

CREATE VIEW vw_reporte_categorias AS
SELECT
    cat.id_categoria,
    cat.nombre AS categoria,
    COALESCE(SUM(CASE WHEN m.tipo = 'ingreso' THEN m.monto ELSE 0 END), 0.00) AS total_ingresos,
    COALESCE(SUM(CASE WHEN m.tipo = 'egreso' THEN m.monto ELSE 0 END), 0.00) AS total_egresos,
    COALESCE(SUM(CASE WHEN m.tipo = 'ingreso' THEN m.monto ELSE -m.monto END), 0.00) AS balance_neto
FROM categorias cat
LEFT JOIN movimientos m ON cat.id_categoria = m.id_categoria
GROUP BY cat.id_categoria, cat.nombre;

CREATE VIEW vw_reporte_cuentas AS
SELECT
    c.id_cuenta,
    c.nombre AS cuenta,
    tc.nombre AS tipo_cuenta,
    c.saldo_inicial,
    COALESCE(SUM(CASE WHEN m.tipo = 'ingreso' THEN m.monto ELSE 0 END), 0.00) AS total_ingresos,
    COALESCE(SUM(CASE WHEN m.tipo = 'egreso' THEN m.monto ELSE 0 END), 0.00) AS total_egresos,
    c.saldo_actual
FROM cuentas c
INNER JOIN tipos_cuenta tc ON c.id_tipo_cuenta = tc.id_tipo_cuenta
LEFT JOIN movimientos m ON c.id_cuenta = m.id_cuenta
GROUP BY c.id_cuenta, c.nombre, tc.nombre, c.saldo_inicial, c.saldo_actual;

CREATE VIEW vw_balance_general AS
SELECT
    (SELECT COALESCE(SUM(monto), 0.00) FROM movimientos WHERE tipo = 'ingreso') AS total_ingresos,
    (SELECT COALESCE(SUM(monto), 0.00) FROM movimientos WHERE tipo = 'egreso') AS total_egresos,
    (SELECT COALESCE(SUM(saldo_actual), 0.00) FROM cuentas) AS saldo_total_actual;