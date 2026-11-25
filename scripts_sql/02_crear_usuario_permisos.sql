-- Crear el usuario (la contraseña debe coincidir con DB_PASSWORD del .env)
-- Si el servidor fuera remoto, usar '%' en vez de 'localhost'
CREATE USER IF NOT EXISTS 'encuestas_user'@'localhost' IDENTIFIED BY 'tu_contraseña';

-- Asignar permisos solo sobre la base de datos del proyecto
GRANT ALL PRIVILEGES ON plataforma_encuestas_db.* TO 'encuestas_user'@'localhost';

-- Aplicar los cambios de privilegios
FLUSH PRIVILEGES;