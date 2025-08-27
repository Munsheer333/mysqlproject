-- SQL Script: Fresher and Experienced Tables

-- Drop tables if they already exist
DROP TABLE IF EXISTS fresher;
DROP TABLE IF EXISTS experienced;

-- =========================
-- Fresher Table
-- =========================
CREATE TABLE fresher (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    qualification VARCHAR(50) NOT NULL,
    pom DECIMAL(5,2) NOT NULL,
    address VARCHAR(200),
    contact_no VARCHAR(15),
    status VARCHAR(15)
);

-- Sample Inserts for Fresher
INSERT INTO fresher (name, qualification, pom, address, contact_no, status) VALUES
('Rahul Kumar', 'B.Tech', 78.50, 'Hyderabad', '9876543210', 'Selected'),
('Anjali Singh', 'MBA', 82.75, 'Bangalore', '9123456789', 'On Hold'),
('Syed Ali', 'MCA', 69.40, 'Chennai', '9988776655', 'Rejected');


-- =========================
-- Experienced Table
-- =========================
CREATE TABLE experienced (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    qualification VARCHAR(50),
    pom DECIMAL(5,2) NOT NULL,
    address VARCHAR(200),
    contact_no VARCHAR(15),
    status VARCHAR(15) NOT NULL,
    years_of_experience VARCHAR(20) NOT NULL,
    designation VARCHAR(50),
    salary DECIMAL(10,2)
);

-- Sample Inserts for Experienced
INSERT INTO experienced (name, qualification, pom, address, contact_no, status, years_of_experience, designation, salary) VALUES
('Vikas Sharma', 'B.Tech', 75.20, 'Pune', '9876501234', 'Selected', '5', 'Software Engineer', 65000.00),
('Neha Gupta', 'MCA', 80.00, 'Delhi', '9898989898', 'On Hold', '3', 'Data Analyst', 48000.50),
('Arjun Reddy', 'MBA', 70.30, 'Hyderabad', '9123001122', 'Rejected', '7', 'Project Manager', 85000.75);
