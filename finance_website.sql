-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Sep 22, 2025 at 10:23 AM
-- Server version: 10.4.28-MariaDB
-- PHP Version: 8.2.4

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `finance_website`
--

-- --------------------------------------------------------

--
-- Table structure for table `risk_profiles`
--

CREATE TABLE `risk_profiles` (
  `id` int(11) NOT NULL,
  `age` varchar(50) DEFAULT NULL,
  `income` varchar(50) DEFAULT NULL,
  `goal` varchar(100) DEFAULT NULL,
  `horizon` varchar(50) DEFAULT NULL,
  `risk` varchar(200) DEFAULT NULL,
  `knowledge` varchar(100) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `risk_profiles`
--

INSERT INTO `risk_profiles` (`id`, `age`, `income`, `goal`, `horizon`, `risk`, `knowledge`, `created_at`) VALUES
(1, 'Under 25', 'Less than $25,000', 'Retirement', 'Short-term (0–3 years)', 'Low – I prefer stability and minimal loss, even if returns are lower', 'Intermediate – I understand basic terms and strategies', '2025-07-15 15:30:17'),
(2, 'Under 25', 'Less than $25,000', 'Retirement', 'Short-term (0–3 years)', 'Low – I prefer stability and minimal loss, even if returns are lower', 'Intermediate – I understand basic terms and strategies', '2025-07-15 15:31:49'),
(3, 'Under 25', 'Less than $25,000', 'Retirement', 'Short-term (0–3 years)', 'Medium – I can handle some ups and downs for better long-term growth', 'Intermediate – I understand basic terms and strategies', '2025-07-15 15:32:20'),
(4, 'Under 25', 'Less than $25,000', 'Growing wealth', 'Medium-term (3–7 years)', 'Medium – I can handle some ups and downs for better long-term growth', 'Intermediate – I understand basic terms and strategies', '2025-07-15 15:32:58'),
(5, '25 – 35', '$25,000 – $50,000', 'Saving for education', 'Medium-term (3–7 years)', 'Low – I prefer stability and minimal loss, even if returns are lower', 'Advanced – I follow markets and manage my own investments', '2025-07-15 15:36:47'),
(6, 'Under 25', '$25,000 – $50,000', 'Growing wealth', 'Medium-term (3–7 years)', 'Medium – I can handle some ups and downs for better long-term growth', 'Intermediate – I understand basic terms and strategies', '2025-07-15 15:41:24');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `password`) VALUES
(1, 'wadud', 'skwadudali48@gmail.com', '$2b$12$7CU3IbPYBDv.aC3EYZSN/es.LtoPypWDomVldPaZjjkeJTss5xRYC'),
(2, 'sk wadud ali', 'sk@gmail.com', '$2b$12$6f95O1aac4uaAGf3ClI2DOU/Wrchy21MCmgojcdZcUFpg2wJ/QGlq'),
(3, 'trisha', 'trisha@gmail.com', '$2b$12$.EksWNqka99ZQbFQK3okleBdKAXkAqqsbQYoADHfBMlHHWI3Mlzja'),
(4, 'skwadud', 'satwick@gmail.com', '$2b$12$EGR6nvZPOsJl/L9cYQA3xeObhI7xFLLmOZKc824zDjjm6rMElpSYa'),
(5, 'abc', 'abc@gmail.com', '$2b$12$coY19LGQ9ohpi3K2mgmzlOhR5sM9MPNFDu0LDL.vCNmFNJFD7BSdW'),
(6, 'n', 'new@gmail.com', '$2b$12$ttU6nTDs5ArUymBxbdBBUuahFfJJS0TZD1/c99PtS.fcqo/2g.eI2'),
(7, '1', '1@gmail.com', '$2b$12$R/HZk8Jbx6dJt5ASdTdglutHzr0KF6if/1yzRYFJUv7vhBPDsmCM6');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `risk_profiles`
--
ALTER TABLE `risk_profiles`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `risk_profiles`
--
ALTER TABLE `risk_profiles`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
