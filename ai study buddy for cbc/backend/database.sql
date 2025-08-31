CREATE DATABASE ai_study_buddy;
USE ai_study_buddy;

CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) UNIQUE NOT NULL,
  email VARCHAR(150) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('student','teacher') DEFAULT 'student',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE flashcards (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(100),
  front TEXT,
  back TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
