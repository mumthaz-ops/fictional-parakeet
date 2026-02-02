-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Apr 28, 2025 at 09:33 AM
-- Server version: 8.0.31
-- PHP Version: 8.0.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `restaurant`
--

-- --------------------------------------------------------

--
-- Table structure for table `addfooditems`
--

DROP TABLE IF EXISTS `addfooditems`;
CREATE TABLE IF NOT EXISTS `addfooditems` (
  `fid` int NOT NULL AUTO_INCREMENT,
  `cid` int NOT NULL,
  `name` varchar(20) NOT NULL,
  `logo` varchar(200) NOT NULL,
  `description` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `price` varchar(10) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `addfooditems`
--

INSERT INTO `addfooditems` (`fid`, `cid`, `name`, `logo`, `description`, `price`) VALUES
(0, 3, 'salad', '/media/Screenshot%202024-07-24%20102943_3F76AaU.png', 'vegitable salad', '$10'),
(7, 7, 'Chicken Tikka', '/media/stock-photo-chicken-tikka-a-delicious-indian-appetizer-marinated-chicken-cubes-aka-kebabs-threaded-on-2450162421.jpg', 'chicken-tikka-a-delicious-indi', '100'),
(8, 7, 'Mutton biriyani', '/media/stock-photo-dum-handi-mutton-biryani-or-gosht-pilaf-is-prepared-in-an-earthen-or-clay-pot-called-haandi-or-1995758066.jpg', 'stock-photo-dum-handi-mutton-b', '250'),
(9, 7, 'chicken Tandoori', '/media/stock-photo-tandoori-chicken-is-an-indian-non-vegetarian-spicy-food-2231161337.jpg', 'photo-tandoori-chicken-is-an-i', '300');

-- --------------------------------------------------------

--
-- Table structure for table `applyleave`
--

DROP TABLE IF EXISTS `applyleave`;
CREATE TABLE IF NOT EXISTS `applyleave` (
  `leaveid` int NOT NULL AUTO_INCREMENT,
  `sid` int NOT NULL,
  `title` varchar(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `msg` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `logo` varchar(255) NOT NULL,
  `status` varchar(30) NOT NULL,
  PRIMARY KEY (`leaveid`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `applyleave`
--

INSERT INTO `applyleave` (`leaveid`, `sid`, `title`, `msg`, `logo`, `status`) VALUES
(1, 1, 'staff', 'staff@gmail.com', '/media/leave_OQm1iDZ.txt', 'Approved'),
(2, 1, 'sw', 'sdff', '/media/Screenshot%202024-07-24%20102943_CmnKwfr.png', 'Approved'),
(3, 1, 'sw', 'sdff', '/media/Screenshot%202024-07-24%20102943_uS7S9tn.png', 'Approved'),
(4, 7, 'PPLY LEAVE', 'FEVER', '/media/Screenshot%20(3).png', 'Approved'),
(5, 1, 'apply leave', 'fever', '/media/class.drawio.png', 'Approved');

-- --------------------------------------------------------

--
-- Table structure for table `category`
--

DROP TABLE IF EXISTS `category`;
CREATE TABLE IF NOT EXISTS `category` (
  `categoryid` int NOT NULL AUTO_INCREMENT,
  `name` varchar(25) NOT NULL,
  `description` varchar(25) NOT NULL,
  `logo` varchar(255) NOT NULL,
  PRIMARY KEY (`categoryid`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `category`
--

INSERT INTO `category` (`categoryid`, `name`, `description`, `logo`) VALUES
(7, 'non vegetarian', '                   xcxvxc', '/media/about-main.jpg'),
(3, 'vegetarian', '                 cfvujhbk', '/media/Screenshot%202024-07-24%20102943_irI3vOG.png'),
(8, 'deserts', 'asbjdjsbfsjdgv', '/media/single_blog_4_26JzeYV.png');

-- --------------------------------------------------------

--
-- Table structure for table `feedback`
--

DROP TABLE IF EXISTS `feedback`;
CREATE TABLE IF NOT EXISTS `feedback` (
  `fid` int NOT NULL AUTO_INCREMENT,
  `uid` int NOT NULL,
  `name` varchar(30) NOT NULL,
  `feedback` varchar(300) NOT NULL,
  `rating` varchar(50) NOT NULL,
  PRIMARY KEY (`fid`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `feedback`
--

INSERT INTO `feedback` (`fid`, `uid`, `name`, `feedback`, `rating`) VALUES
(1, 1, 'b n nbk', 'kmlml', '2'),
(2, 1, 'abc', 'nmn,n', '3'),
(3, 1, 'mumthaz', 'good', '4');

-- --------------------------------------------------------

--
-- Table structure for table `foodbooking`
--

DROP TABLE IF EXISTS `foodbooking`;
CREATE TABLE IF NOT EXISTS `foodbooking` (
  `fbid` int NOT NULL AUTO_INCREMENT,
  `uid` int NOT NULL,
  `rid` int NOT NULL,
  `pid` varchar(25) NOT NULL,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `total` varchar(25) NOT NULL,
  `pstatus` varchar(20) NOT NULL,
  PRIMARY KEY (`fbid`)
) ENGINE=MyISAM AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `foodbooking`
--

INSERT INTO `foodbooking` (`fbid`, `uid`, `rid`, `pid`, `name`, `total`, `pstatus`) VALUES
(10, 1, 34, '[\"9\"]', '\"[(\'chicken Tandoori\',)] \"', '300.00', 'Not Paid'),
(9, 1, 34, '[\"9\"]', '\"[(\'chicken Tandoori\',)] \"', '300.00', 'Not Paid'),
(8, 1, 35, '[\"9\"]', '\"[(\'chicken Tandoori\',)] \"', '300.00', 'Not Paid'),
(7, 1, 34, '[\"7\", \"8\", \"9\"]', '\"[(\'Chicken Tikka\',)] [(\'Mutton biriyani\',)] [(\'chicken Tandoori\',)] \"', '650.00', 'Paid');

-- --------------------------------------------------------

--
-- Table structure for table `login`
--

DROP TABLE IF EXISTS `login`;
CREATE TABLE IF NOT EXISTS `login` (
  `username` varchar(20) NOT NULL,
  `password` varchar(20) NOT NULL,
  `role` varchar(20) NOT NULL,
  `status` int NOT NULL
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `login`
--

INSERT INTO `login` (`username`, `password`, `role`, `status`) VALUES
('admin@gmail.com', 'admin', 'admin', 1),
('abc@gmail.com', 'abc', 'user', 1),
('staff@gmail.com', 'staff', 'staff', 1),
('mumthazsiyad@gmail.c', 'mumthaz', 'staff', 0),
('anusree@email.com', 'anusree', 'user', 1),
('mumthazsiyad075@gmai', 'mumthaz', 'user', 1),
('adarsh@gmail.com', 'adarsh', 'user', 1),
('vinodh@gmail.com', 'vinodh', 'user', 1),
('user@gmail.com', 'user', 'user', 1),
('mumthaz1@gamil.com', 'mumthaz', 'staff', 0),
('eldhose@gmail.com', '12345', 'staff', 1),
('devika@gmail.com', '12345', 'user', 1),
('akinesh@gmail.com', '$2b$12$d.sWFR7LaDRCy', 'user', 1);

-- --------------------------------------------------------

--
-- Table structure for table `payment`
--

DROP TABLE IF EXISTS `payment`;
CREATE TABLE IF NOT EXISTS `payment` (
  `pid` int NOT NULL AUTO_INCREMENT,
  `fbid` int NOT NULL,
  `rid` int NOT NULL,
  `uid` int NOT NULL,
  `cardtype` varchar(20) NOT NULL,
  `cardnumber` varchar(16) NOT NULL,
  `cvv` int NOT NULL,
  `amount` int NOT NULL,
  PRIMARY KEY (`pid`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `payment`
--

INSERT INTO `payment` (`pid`, `fbid`, `rid`, `uid`, `cardtype`, `cardnumber`, `cvv`, `amount`) VALUES
(1, 0, 0, 0, 'credit', '1234567788991111', 123, 380),
(2, 0, 0, 1, 'credit', '1234567788991111', 123, 10),
(3, 0, 0, 1, 'credit', '1234567788991111', 123, 10),
(4, 0, 0, 1, 'credit', '1234567788991111', 123, 550),
(5, 0, 0, 1, 'credit', '7778854125847963', 122, 10),
(6, 0, 0, 1, 'debit', '7778854125847963', 122, 10),
(7, 0, 30, 1, 'None', 'None', 0, 0),
(8, 0, 35, 1, 'None', 'None', 0, 0),
(9, 7, 0, 1, 'credit', '1234123412341234', 123, 650);

-- --------------------------------------------------------

--
-- Table structure for table `register`
--

DROP TABLE IF EXISTS `register`;
CREATE TABLE IF NOT EXISTS `register` (
  `uid` int NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `email` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(20) NOT NULL,
  `mobile` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  PRIMARY KEY (`uid`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `register`
--

INSERT INTO `register` (`uid`, `name`, `email`, `password`, `mobile`) VALUES
(1, 'abc', 'abc@gmail.com', 'abc', '09876543211'),
(7, 'user', 'user@gmail.com', 'user', '09876543211'),
(8, 'devika', 'devika@gmail.com', '12345', '9874563210'),
(9, 'akinesh', 'akinesh@gmail.com', '$2b$12$d.sWFR7LaDRCy', '7410255863');

-- --------------------------------------------------------

--
-- Table structure for table `reservation`
--

DROP TABLE IF EXISTS `reservation`;
CREATE TABLE IF NOT EXISTS `reservation` (
  `rid` int NOT NULL AUTO_INCREMENT,
  `uid` int NOT NULL,
  `name` varchar(20) NOT NULL,
  `email` varchar(30) NOT NULL,
  `phone` int NOT NULL,
  `persons` int NOT NULL,
  `bdate` date NOT NULL,
  `btime` time NOT NULL,
  `fp` varchar(20) NOT NULL,
  `pstatus` varchar(50) NOT NULL,
  PRIMARY KEY (`rid`)
) ENGINE=MyISAM AUTO_INCREMENT=36 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `reservation`
--

INSERT INTO `reservation` (`rid`, `uid`, `name`, `email`, `phone`, `persons`, `bdate`, `btime`, `fp`, `pstatus`) VALUES
(30, 1, 'abc', 'abc@gmail.com', 2147483647, 3, '2025-04-16', '00:00:00', 'Yes', 'Paid'),
(29, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-05', '00:00:00', 'Yes', ''),
(24, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-18', '00:00:00', 'Yes', 'Not Paid'),
(25, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-18', '00:00:00', 'Yes', 'Not Paid'),
(26, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-18', '00:00:00', 'Yes', ''),
(27, 1, 'abc', 'abc@gmail.com', 2147483647, 1, '2025-04-25', '00:00:00', 'Yes', ''),
(28, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-24', '00:00:00', 'Yes', ''),
(31, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-17', '00:00:00', 'Yes', ''),
(32, 1, 'abc', 'abc@gmail.com', 2147483647, 2, '2025-04-18', '00:00:00', 'Yes', ''),
(33, 1, 'resmi', 'resmi@gmail.com', 2147483647, 3, '2025-05-02', '12:04:00', 'Yes', 'Not Paid'),
(34, 1, 'anju anju', 'anju@gmail.com', 2147483647, 2, '2025-05-09', '18:06:00', 'Yes', 'Not Paid'),
(35, 1, 'anju anju', 'anju@gmail.com', 2147483647, 2, '2025-05-09', '18:06:00', 'No', 'Paid');

-- --------------------------------------------------------

--
-- Table structure for table `salary`
--

DROP TABLE IF EXISTS `salary`;
CREATE TABLE IF NOT EXISTS `salary` (
  `said` int NOT NULL AUTO_INCREMENT,
  `sid` int NOT NULL,
  `sdate` date NOT NULL,
  `samount` int NOT NULL,
  PRIMARY KEY (`said`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `salary`
--

INSERT INTO `salary` (`said`, `sid`, `sdate`, `samount`) VALUES
(1, 1, '2025-04-26', 10000),
(2, 1, '2025-04-09', 0);

-- --------------------------------------------------------

--
-- Table structure for table `staffregistration`
--

DROP TABLE IF EXISTS `staffregistration`;
CREATE TABLE IF NOT EXISTS `staffregistration` (
  `sid` int NOT NULL AUTO_INCREMENT,
  `name` varchar(20) NOT NULL,
  `phone` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `email` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `password` varchar(20) NOT NULL,
  `logo` varchar(300) NOT NULL,
  `status` varchar(20) NOT NULL,
  PRIMARY KEY (`sid`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `staffregistration`
--

INSERT INTO `staffregistration` (`sid`, `name`, `phone`, `email`, `password`, `logo`, `status`) VALUES
(1, 'staff', '0987654321', 'Staff@Gmail.com', 'staff', '/media/Screenshot%202024-07-24%20102943.png', 'Approved'),
(8, 'eldhose', '9567300713', 'eldhose@gmail.com', '12345', '/media/single_blog_4.png', 'Approved'),
(7, 'mumthaz', '741258963', 'mumthaz1@gamil.com', 'mumthaz', '/media/Screenshot%202024-07-24%20102943_9FPya8h.png', 'Processing');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
