SHOW DATABASES;
CREATE DATABASE AlkeWallet;
USE AlkeWallet;
SELECT DATABASE();
CREATE TABLE moneda (
    currency_id INT AUTO_INCREMENT PRIMARY KEY,
    currency_name VARCHAR(50) NOT NULL,
    currency_symbol VARCHAR(10) NOT NULL
);
CREATE TABLE usuario (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL UNIQUE,
    contrasena VARCHAR(255) NOT NULL,
    saldo DECIMAL(15,2) NOT NULL DEFAULT 0.00,
    currency_id INT NOT NULL,
    FOREIGN KEY (currency_id) REFERENCES moneda(currency_id)
);
CREATE TABLE transaccion (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    sender_user_id INT NOT NULL,
    receiver_user_id INT NOT NULL,
    importe DECIMAL(15,2) NOT NULL,
    transaction_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (sender_user_id) REFERENCES usuario(user_id),
    FOREIGN KEY (receiver_user_id) REFERENCES usuario(user_id)
);
INSERT INTO moneda (currency_name, currency_symbol) VALUES
('C-Bill', 'CBL'),
('Solari', 'SOL'),
('Zeni', 'ZEN');
SELECT * FROM moneda;
INSERT INTO usuario (nombre, correo, contrasena, saldo, currency_id) VALUES
('Justin Allard', 'chinont@email.com', '1234', 1000.00, 1),
('Roma Atanis', 'china@mentat.com', '1234', 750.00, 2),
('Mister Satan', 'mepegotaopaipai@email.com', '1234', 500.00, 3);
SELECT * FROM usuario;
INSERT INTO transaccion (sender_user_id, receiver_user_id, importe) VALUES
(1, 2, 100.00),
(2, 1, 50.00),
(3, 1, 200.00),
(1, 3, 75.00);
SELECT * FROM transaccion;
SELECT 
    u.user_id,
    u.nombre,
    u.correo,
    u.saldo,
    m.currency_name,
    m.currency_symbol
FROM usuario u
JOIN moneda m ON u.currency_id = m.currency_id
WHERE u.user_id = 1;
SELECT 
    u.user_id,
    u.nombre,
    m.currency_name,
    t.transaction_id,
    t.importe,
    t.transaction_date,
    t.sender_user_id,
    t.receiver_user_id
FROM usuario u
JOIN moneda m ON u.currency_id = m.currency_id
LEFT JOIN transaccion t 
    ON u.user_id = t.sender_user_id 
    OR u.user_id = t.receiver_user_id
WHERE u.user_id = 1;
SELECT 
    m.currency_name,
    COUNT(u.user_id) AS cantidad_usuarios
FROM moneda m
LEFT JOIN usuario u ON m.currency_id = u.currency_id
GROUP BY m.currency_name;
SELECT 
    u.nombre,
    u.saldo,
    m.currency_name
FROM usuario u
JOIN moneda m ON u.currency_id = m.currency_id
ORDER BY u.saldo DESC;
SELECT 
    t.transaction_id,
    emisor.nombre AS emisor,
    receptor.nombre AS receptor,
    t.importe,
    t.transaction_date
FROM transaccion t
JOIN usuario emisor ON t.sender_user_id = emisor.user_id
JOIN usuario receptor ON t.receiver_user_id = receptor.user_id
ORDER BY t.transaction_date DESC;
SELECT COUNT(*) FROM usuario;
SELECT COUNT(*) FROM moneda;
SELECT COUNT(*) FROM transaccion;
SELECT 
    u.nombre,
    m.currency_name
FROM usuario u
JOIN moneda m ON u.currency_id = m.currency_id
WHERE u.user_id = 1;
SELECT * FROM transaccion;
SELECT *
FROM transaccion
WHERE sender_user_id = 1;
UPDATE usuario
SET correo = 'noexisto@email.com'
WHERE user_id = 2;
SELECT user_id, nombre, correo 
FROM usuario 
WHERE user_id = 2;
DELETE FROM transaccion
WHERE transaction_id = 4;
INSERT INTO transaccion (sender_user_id, receiver_user_id, importe)
VALUES (2, 3, 120.00);
START TRANSACTION;
UPDATE usuario
SET saldo = saldo - 80.00
WHERE user_id = 1;
UPDATE usuario
SET saldo = saldo + 80.00
WHERE user_id = 2;
INSERT INTO transaccion (sender_user_id, receiver_user_id, importe)
VALUES (1, 2, 80.00);
COMMIT;
SELECT user_id, nombre, saldo FROM usuario;
START TRANSACTION;
INSERT INTO transaccion (sender_user_id, receiver_user_id, importe)
VALUES (1, 999, 50.00);
ROLLBACK;