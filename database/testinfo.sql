-- Datos para prueba de sistema
USE gastos_personales;

INSERT INTO cuentas (nombre, id_tipo_cuenta, saldo_inicial, saldo_actual) VALUES
('Debajo del colchón', 1, 1500.00, 1500.00),
('BAC Ahorro', 2, 5000.00, 5000.00),
('Ficohsa Débito', 3, 2500.00, 2500.00),
('Visa Crédito', 4, 0.00, 0.00),
('Tigo Money', 5, 800.00, 800.00);

INSERT INTO movimientos (descripcion, monto, tipo, fecha_movimiento, id_cuenta, id_categoria) VALUES
('Pago quincenal', 8500.00, 'ingreso', '2026-11-15', 2, 4),
('Almuerzo en cafetería', 180.00, 'egreso', '2026-11-16', 1, 1),
('Recarga de combustible', 650.00, 'egreso', '2026-11-17', 3, 2),
('Pago de matrícula', 3200.00, 'egreso', '2026-11-18', 2, 3),
('Cena con amigos', 450.00, 'egreso', '2026-11-20', 4, 5),
('Regalo de cumpleaños', 1000.00, 'ingreso', '2026-11-22', 1, 6);