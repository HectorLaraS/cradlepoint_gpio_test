CREATE DATABASE netcloud_gpio;

CREATE TABLE grupos (
    id BIGINT PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL
);


SELECT * FROM netcloud_gpio.dbo.grupos;