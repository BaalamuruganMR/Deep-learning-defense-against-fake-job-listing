-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: May 03, 2024 at 09:00 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `fake_job`
--

-- --------------------------------------------------------

--
-- Table structure for table `vh_admin`
--

CREATE TABLE `vh_admin` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `email` varchar(40) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vh_admin`
--

INSERT INTO `vh_admin` (`username`, `password`, `email`) VALUES
('admin', 'admin', 'bgeduscanner@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `vh_jobseeker`
--

CREATE TABLE `vh_jobseeker` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `address` varchar(20) NOT NULL,
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `register_date` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vh_jobseeker`
--

INSERT INTO `vh_jobseeker` (`id`, `name`, `mobile`, `email`, `address`, `username`, `password`, `register_date`) VALUES
(1, 'Kumar', 96385274156, 'kumarh01@gmail.com', 'H31', 'Kum@123', 'CSE', '13-02-2024');

-- --------------------------------------------------------

--
-- Table structure for table `vh_job_provider_register`
--

CREATE TABLE `vh_job_provider_register` (
  `id` int(11) NOT NULL,
  `hr_name` varchar(20) NOT NULL,
  `company_name` varchar(50) NOT NULL,
  `services` varchar(100) NOT NULL,
  `location` varchar(50) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `hr_id` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `approved_status` int(11) NOT NULL,
  `register_date` varchar(20) NOT NULL,
  `placement` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vh_job_provider_register`
--

INSERT INTO `vh_job_provider_register` (`id`, `hr_name`, `company_name`, `services`, `location`, `mobile`, `email`, `hr_id`, `password`, `approved_status`, `register_date`, `placement`) VALUES
(1, 'Subash', 'RRM', 'Software Development', 'Chennai', 8927536814, 'subashrrm@gmail.com', 'RR025', '123456', 1, '30-01-2024', 'P11'),
(2, 'Dharani', 'HCL', 'Software Development', 'Chennai', 9638527415, 'dharanihcl@hcl.com', 'R002', 'Dha@123', 1, '13-02-2024', 'P11'),
(3, 'Raja', 'Mind', 'Web', 'Chennai', 8838468320, 'exsample74@gmail.com', 'R003', 'Raj@123', 1, '03-05-2024', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `vh_placement`
--

CREATE TABLE `vh_placement` (
  `id` int(11) NOT NULL,
  `name` varchar(20) NOT NULL,
  `mobile` bigint(20) NOT NULL,
  `email` varchar(40) NOT NULL,
  `staff_id` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `register_date` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vh_placement`
--

INSERT INTO `vh_placement` (`id`, `name`, `mobile`, `email`, `staff_id`, `password`, `register_date`) VALUES
(2, 'Deepan', 9638527538, 'deepanpl01@gmail.com', 'P11', 'Dee@123', '13-02-2024');

-- --------------------------------------------------------

--
-- Table structure for table `vh_vacancy`
--

CREATE TABLE `vh_vacancy` (
  `id` int(11) NOT NULL,
  `job_title` varchar(20) NOT NULL,
  `dept` varchar(40) NOT NULL,
  `salary` varchar(20) NOT NULL,
  `company` varchar(40) NOT NULL,
  `description` varchar(300) NOT NULL,
  `requirement` varchar(50) NOT NULL,
  `logo` varchar(20) NOT NULL,
  `question` varchar(50) NOT NULL,
  `emp_type` varchar(20) NOT NULL,
  `exp` varchar(30) NOT NULL,
  `education` varchar(30) NOT NULL,
  `username` varchar(30) NOT NULL,
  `status` int(5) NOT NULL,
  `location` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `vh_vacancy`
--

INSERT INTO `vh_vacancy` (`id`, `job_title`, `dept`, `salary`, `company`, `description`, `requirement`, `logo`, `question`, `emp_type`, `exp`, `education`, `username`, `status`, `location`) VALUES
(1, 'Accountant', 'Finanance', '300000.0', 'Hana Enterprises', 'We are seeking a talented and experienced Software Developer to join our dynamic team. The ideal candidate will be responsible for developing high-quality software solutions, contributing to all phases of the development lifecycle, and collaborating investment to get the job to define, design, and s', '78% in Bachelor of Commerce', '2', 'No', 'Fresher', '0-1', 'B.com', '', 0, 'Chennai'),
(2, 'Web Developer', 'IT', '1000000.0', 'Hana Solutions', 'Something', 'Investment', '1', 'No', 'Fresher', '0-1', 'CS, IT', '', 1, 'Chennai');
