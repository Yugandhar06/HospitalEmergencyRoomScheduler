CREATE DATABASE hospital_db;

USE hospital_db;

CREATE TABLE surgeries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id VARCHAR(50),
    duration INT,
    priority INT,
    surgeon VARCHAR(100),
    room_id INT,
    start_time INT,
    end_time INT
);