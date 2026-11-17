/*========================================= 
 - DATABASE:cronograma_mantenimiento
 - BY: Luis A. Sarmiento D.
 - DATE: 11-11-2026
=========================================*/
CREATE DATABASE cronograma_mantenimiento;

-- Tables
CREATE TABLE area(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	area VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE rol(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	rol VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE "user"(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	document VARCHAR(50) NOT NULL UNIQUE,
	first_name VARCHAR(20) NOT NULL,
	second_name VARCHAR(20) NULL,
	first_surname VARCHAR(20) NOT NULL,
	second_surname VARCHAR(20) NULL,
	id_rol INT NOT NULL,
	id_area INT NOT NULL
);

CREATE TABLE cpu(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	cpu VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE ram(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	ram VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE disk(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	disk VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE gpu( -- speed for ram, disk, cpu, gpu
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	gpu VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE capacity_storage( -- storage for ram, disk, cpu, gpu
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	storage VARCHAR(10) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE capacity_speed( -- speed for ram, disk, cpu, gpu
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	speed VARCHAR(10) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE type_software(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	type_software VARCHAR(50) NOT NULL,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE software(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	software VARCHAR(50) NOT NULL,
	id_type_software INT NOT NULL,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE supplier(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	company_name VARCHAR(100) NOT NULL UNIQUE,
	nit  INT NOT NULL UNIQUE,
	rol VARCHAR(20) NOT NULL,
	number VARCHAR(15) NOT NULL UNIQUE
);

CREATE TABLE brand(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	brand VARCHAR(20) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE device_model(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	device_model VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE "location"(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	"location" VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

CREATE TABLE device(
	-- basic info
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	id_brand INT NOT NULL, -- marca
	id_device_model INT NOT NULL, -- modelo
	serial VARCHAR(50) NOT NULL UNIQUE, -- serial 
	shield VARCHAR(4) NOT NULL UNIQUE CHECK (LENGTH(shield) = 4), --placa
	id_location INT NOT NULL,
	-- nex date
	useful_life TIMESTAMP NOT NULL,
	-- supplier notes
	id_supplier INT NULL ,
	warranty BOOL NULL DEFAULT True,
	date_warranty TIMESTAMP NULL,
	-- managers
	id_technician INT NOT NULL,
	date_creation TIMESTAMP NULL,
	id_manager_system INT NOT NULL,
	date_creation_2 TIMESTAMP NULL,
	-- domain
	desktop_name VARCHAR(50) NOT NULL,
	is_domain BOOL NOT NULL DEFAULT True
);

CREATE TABLE list_software(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	id_device INT NOT NULL
);

CREATE TABLE detail_list_software(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	id_list_software INT NOT NULL,
	id_software INT NOT NULL,
	is_installed BOOL NOT NULL DEFAULT True
);

CREATE TABLE detail_device(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	id_device INT NOT NULL, 
	-- HARDWARE
	id_cpu INT NOT NULL REFERENCES cpu(id),
	id_type_ram INT NOT NULL REFERENCES ram(id),
	id_size_ram INT NOT NULL,
	id_speed_ram INT NOT NULL,
	id_type_disk INT NOT NULL REFERENCES disk(id),
	id_size_disk INT NOT NULL,
	id_speed_disk INT NOT NULL,
	id_gpu INT NOT NULL REFERENCES gpu(id),
	id_size_gpu INT NOT NULL,
	id_speed_gpu INT NOT NULL,
	-- ID SOFTWARE
	id_list_software INT NOT NULL, 
	-- DEVELOP NOTES
	temperature INT NOT NULL DEFAULT 33,
	humidity INT NULL,
	energy INT NOT NULL DEFAULT 110
);

CREATE TABLE type_maintenance(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	type_maintenance VARCHAR(20) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL 
);

CREATE TABLE maintenance_status(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	maintenance_status VARCHAR(20) NOT NULL UNIQUE,
	description VARCHAR(200) NOT NULL 
);

CREATE TABLE maintenance(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	description TEXT NOT NULL,
	date_start TIMESTAMP NOT NULL,
	date_end TIMESTAMP NOT NULL CHECK (date_start<date_end),
	id_initial_status INT NOT NULL ,
	id_final_status INT NOT NULL ,
	is_finalized BOOL NOT NULL,
	observations TEXT NOT NULL,
	id_technician INT NOT NULL ,
	id_device INT NOT NULL ,
	id_type_maintenance INT NOT NULL
);

CREATE TABLE type_task(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	type_task VARCHAR(20) NOT NULL UNIQUE,
	description VARCHAR(200) NOT NULL 
);

CREATE TABLE task(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	title VARCHAR(20) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL,
	date_start TIMESTAMP NOT NULL,
	date_ending TIMESTAMP NOT NULL CHECK (date_ending>date_start),
	observations VARCHAR(100) NOT NULL,
	id_device  INT NOT NULL,
	id_technician INT NOT NULL,
	id_type_task  INT NOT NULL
);

CREATE TABLE project(
	id INT GENERATED ALWAYS AS IDENTITY NOT NULL PRIMARY KEY,
	project VARCHAR(50) NOT NULL UNIQUE,
	description VARCHAR(500) NOT NULL
);

-- Constraints Foreign Key
ALTER TABLE "user"
ADD CONSTRAINT rol_to_user
FOREIGN KEY (id_rol) REFERENCES rol(id);

ALTER TABLE "user"
ADD CONSTRAINT area_to_user
FOREIGN KEY (id_area) REFERENCES area(id);

ALTER TABLE software
ADD CONSTRAINT type_software_to_software
FOREIGN KEY (id_type_software) REFERENCES type_software(id);

ALTER TABLE detail_list_software
ADD CONSTRAINT software_to_list_software
FOREIGN KEY (id_software) REFERENCES software(id);

ALTER TABLE list_software
ADD CONSTRAINT device_to_list_software
FOREIGN KEY (id_device) REFERENCES device(id);

ALTER TABLE maintenance
ADD CONSTRAINT maintenance_status_to_maintenance
FOREIGN KEY (id_initial_status) REFERENCES maintenance_status(id);

ALTER TABLE maintenance
ADD CONSTRAINT maintenance_status_to_maintenance_f
FOREIGN KEY (id_final_status) REFERENCES maintenance_status(id);

ALTER TABLE maintenance
ADD CONSTRAINT type_maintenance_to_maintenance
FOREIGN KEY (id_type_maintenance) REFERENCES type_maintenance(id);

ALTER TABLE maintenance
ADD CONSTRAINT technician_to_maintenance
FOREIGN KEY (id_technician) REFERENCES "user"(id);

ALTER TABLE maintenance
ADD CONSTRAINT device_to_maintenance
FOREIGN KEY (id_device) REFERENCES device(id);

ALTER TABLE task
ADD CONSTRAINT technician_to_task
FOREIGN KEY (id_technician) REFERENCES "user"(id);

ALTER TABLE task
ADD CONSTRAINT device_to_task
FOREIGN KEY (id_device) REFERENCES device(id);

ALTER TABLE task
ADD CONSTRAINT type_task_to_task
FOREIGN KEY (id_type_task) REFERENCES type_task(id);

ALTER TABLE device
ADD CONSTRAINT brand_to_task
FOREIGN KEY (id_brand) REFERENCES brand(id);

ALTER TABLE device
ADD CONSTRAINT device_model_to_task
FOREIGN KEY (id_device_model) REFERENCES device_model(id);

ALTER TABLE device
ADD CONSTRAINT location_to_task
FOREIGN KEY (id_location) REFERENCES "location"(id);

ALTER TABLE device
ADD CONSTRAINT supplier_to_task
FOREIGN KEY (id_supplier) REFERENCES supplier(id);

ALTER TABLE device
ADD CONSTRAINT technician_to_device
FOREIGN KEY (id_technician) REFERENCES "user"(id);

ALTER TABLE device
ADD CONSTRAINT manager_system_to_device
FOREIGN KEY (id_manager_system) REFERENCES "user"(id);

ALTER TABLE detail_list_software
ADD CONSTRAINT list_software_to_detail_list_software
FOREIGN KEY (id_list_software) REFERENCES list_software(id);

ALTER TABLE detail_list_software
ADD CONSTRAINT software_to_detail_list_software
FOREIGN KEY (id_software) REFERENCES software(id);

ALTER TABLE detail_device
ADD CONSTRAINT cpu_to_detail_device
FOREIGN KEY (id_cpu) REFERENCES cpu(id);

ALTER TABLE detail_device
ADD CONSTRAINT ram_to_detail_device
FOREIGN KEY (id_type_ram) REFERENCES ram(id);

ALTER TABLE detail_device
ADD CONSTRAINT size_ram_to_detail_device
FOREIGN KEY (id_size_ram) REFERENCES capacity_storage(id);

ALTER TABLE detail_device
ADD CONSTRAINT speed_ram_to_detail_device
FOREIGN KEY (id_speed_ram) REFERENCES capacity_speed(id);

ALTER TABLE detail_device
ADD CONSTRAINT disk_to_detail_device
FOREIGN KEY (id_type_disk) REFERENCES disk(id);

ALTER TABLE detail_device
ADD CONSTRAINT size_disk_to_detail_device
FOREIGN KEY (id_size_disk) REFERENCES capacity_storage(id);

ALTER TABLE detail_device
ADD CONSTRAINT speed_disk_to_detail_device
FOREIGN KEY (id_speed_disk) REFERENCES capacity_speed(id);

ALTER TABLE detail_device
ADD CONSTRAINT gpu_to_detail_device
FOREIGN KEY (id_gpu) REFERENCES gpu(id);

ALTER TABLE detail_device
ADD CONSTRAINT size_gpu_to_detail_device
FOREIGN KEY (id_size_gpu) REFERENCES capacity_storage(id);

ALTER TABLE detail_device
ADD CONSTRAINT speed_gpu_to_detail_device
FOREIGN KEY (id_speed_gpu) REFERENCES capacity_speed(id);

ALTER TABLE detail_device
ADD CONSTRAINT list_software_to_detail_device
FOREIGN KEY (id_list_software) REFERENCES list_software(id);