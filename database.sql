-- =====================================================
-- Internship Management System - Database Schema
-- =====================================================
-- NOTE (progress build): per the Software Project Plan, database design
-- was completed in full during the Design phase (Weeks 3-4), so all 6
-- tables are created here. The current ~40% code delivery (Login &
-- Authentication + Student & Company Management modules) only reads and
-- writes the admin, student, and company tables. The internship,
-- application, and mentor tables are already in place, ready for the
-- Internship / Application / Mentor Allocation modules in the next phase.
-- =====================================================

DROP DATABASE IF EXISTS internship_management;
CREATE DATABASE internship_management;
USE internship_management;

-- =====================================================
-- 1. ADMIN TABLE
-- =====================================================
CREATE TABLE admin (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

-- =====================================================
-- 2. STUDENT TABLE
-- =====================================================
CREATE TABLE student (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100),
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    academic_year VARCHAR(20),
    password VARCHAR(255) NOT NULL
);

-- =====================================================
-- 3. COMPANY TABLE
-- =====================================================
CREATE TABLE company (
    company_id INT AUTO_INCREMENT PRIMARY KEY,
    company_name VARCHAR(150) NOT NULL,
    location VARCHAR(150),
    email VARCHAR(100) UNIQUE NOT NULL,
    contact_number VARCHAR(20),
    password VARCHAR(255) NOT NULL
);

-- =====================================================
-- 4. MENTOR TABLE  (schema ready; no code uses it yet)
-- =====================================================
CREATE TABLE mentor (
    mentor_id INT AUTO_INCREMENT PRIMARY KEY,
    mentor_name VARCHAR(100) NOT NULL,
    department VARCHAR(100),
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);

-- =====================================================
-- 5. INTERNSHIP TABLE  (schema ready; no code uses it yet)
-- =====================================================
CREATE TABLE internship (
    internship_id INT AUTO_INCREMENT PRIMARY KEY,
    company_id INT NOT NULL,
    title VARCHAR(150) NOT NULL,
    duration VARCHAR(50),
    stipend DOUBLE,
    eligibility VARCHAR(200),
    CONSTRAINT fk_internship_company
        FOREIGN KEY (company_id) REFERENCES company(company_id)
        ON DELETE CASCADE ON UPDATE CASCADE
);

-- =====================================================
-- 6. APPLICATION TABLE  (schema ready; no code uses it yet)
-- =====================================================
CREATE TABLE application (
    application_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    internship_id INT NOT NULL,
    application_date DATE NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    mentor_id INT,
    CONSTRAINT fk_application_student
        FOREIGN KEY (student_id) REFERENCES student(student_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_application_internship
        FOREIGN KEY (internship_id) REFERENCES internship(internship_id)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_application_mentor
        FOREIGN KEY (mentor_id) REFERENCES mentor(mentor_id)
        ON DELETE SET NULL ON UPDATE CASCADE
);

-- =====================================================
-- SEED DATA (plain-text passwords for now --
-- see password_util.py for the BCrypt upgrade path)
-- =====================================================

INSERT INTO admin (name, email, password) VALUES
('System Admin', 'admin@ims.com', 'admin123');

INSERT INTO student (name, department, email, phone, academic_year, password) VALUES
('Arjun Kumar', 'Computer Science', 'arjun@student.com', '9876543210', '3rd Year', 'student123');

INSERT INTO company (company_name, location, email, contact_number, password) VALUES
('TechNova Solutions', 'Chennai, India', 'hr@technova.com', '9123456780', 'company123');

INSERT INTO mentor (mentor_name, department, email, password) VALUES
('Dr. Priya Sharma', 'Computer Science', 'priya@ims.com', 'mentor123');

INSERT INTO internship (company_id, title, duration, stipend, eligibility) VALUES
(1, 'Full Stack Developer Intern', '3 Months', 15000, 'CSE / IT students, 2nd year and above');

INSERT INTO application (student_id, internship_id, application_date, status, mentor_id) VALUES
(1, 1, CURDATE(), 'Pending', 1);
