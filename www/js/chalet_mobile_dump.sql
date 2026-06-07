-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: chalet_mobile_db
-- ------------------------------------------------------
-- Server version	10.4.32-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `contact_messages`
--

DROP TABLE IF EXISTS `contact_messages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `contact_messages` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  `email` varchar(150) NOT NULL,
  `phone` varchar(30) DEFAULT NULL,
  `message` text NOT NULL,
  `wilaya` varchar(100) DEFAULT NULL,
  `status` varchar(30) NOT NULL,
  `agent_reply` text DEFAULT NULL,
  `assigned_agent_id` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `assigned_agent_id` (`assigned_agent_id`),
  CONSTRAINT `contact_messages_ibfk_1` FOREIGN KEY (`assigned_agent_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `contact_messages`
--

LOCK TABLES `contact_messages` WRITE;
/*!40000 ALTER TABLE `contact_messages` DISABLE KEYS */;
INSERT INTO `contact_messages` VALUES (1,'ac','ashtaxdm@gmail.com','','BNJR','','traite','',NULL,'2026-04-13 10:25:44'),(2,'ac','ashtaxdm@gmail.com','','BNJR','','lu',NULL,NULL,'2026-04-13 10:25:51'),(3,'acil','ashtaxdm@gmail.com','','CC','','traite','CC',NULL,'2026-04-13 10:26:18'),(4,'acil','ashtaxdm@gmail.com','','WW','Oran','lu',NULL,NULL,'2026-04-13 10:30:01'),(5,'acil','ashtaxdm@gmail.com','','JE VEUX UNE VISITE','','traite','SALAM',NULL,'2026-04-13 12:49:09'),(6,'acil','ashtaxdm@gmail.com','','bonjour','','traite','cc',NULL,'2026-04-13 13:29:48'),(7,'acil','ashtaxdm@gmail.com','','CC','','traite','',NULL,'2026-04-13 14:41:36'),(8,'ac','ashtaxdm@gmail.com','','CC','','traite','',NULL,'2026-04-14 12:46:09'),(9,'acil','ashtaxdm@gmail.com','','BONJOUR JE VEUX UNE VISITE','','traite','CEST BON',NULL,'2026-04-14 14:27:41'),(10,'acil','ashtaxdm@gmail.com','','CCCCCCCCCCCCCCCCCCC','','traite','BB',NULL,'2026-04-26 19:42:51'),(11,'ac','ashtaxdm@gmail.com','','ALLO','','traite','BNJR',NULL,'2026-04-26 20:15:38');
/*!40000 ALTER TABLE `contact_messages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `internal_messages`
--

DROP TABLE IF EXISTS `internal_messages`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `internal_messages` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `sender_id` int(11) NOT NULL,
  `receiver_id` int(11) NOT NULL,
  `content` text NOT NULL,
  `is_read` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `sender_id` (`sender_id`),
  KEY `receiver_id` (`receiver_id`),
  CONSTRAINT `internal_messages_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`),
  CONSTRAINT `internal_messages_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `internal_messages`
--

LOCK TABLES `internal_messages` WRITE;
/*!40000 ALTER TABLE `internal_messages` DISABLE KEYS */;
/*!40000 ALTER TABLE `internal_messages` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `quote_requests`
--

DROP TABLE IF EXISTS `quote_requests`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `quote_requests` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `client_name` varchar(150) NOT NULL,
  `phone` varchar(30) NOT NULL,
  `email` varchar(150) NOT NULL,
  `wilaya` varchar(100) NOT NULL,
  `chalet_type` varchar(50) NOT NULL,
  `model` varchar(150) DEFAULT NULL,
  `surface` float DEFAULT NULL,
  `usage_type` varchar(100) DEFAULT NULL,
  `priority` varchar(100) DEFAULT NULL,
  `options` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`options`)),
  `total_price` float NOT NULL,
  `status` varchar(50) NOT NULL DEFAULT 'Nouveau',
  `message` text DEFAULT NULL,
  `agent_note` text DEFAULT NULL,
  `visite_requested` tinyint(1) DEFAULT NULL,
  `visite_date` varchar(20) DEFAULT NULL,
  `visite_heure` varchar(10) DEFAULT NULL,
  `visite_confirmed` tinyint(1) DEFAULT NULL,
  `assigned_agent_id` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `updated_at` datetime DEFAULT NULL,
  `delai_fabrication` int(11) DEFAULT NULL,
  `date_debut_construction` varchar(20) DEFAULT NULL,
  `date_livraison_prevue` varchar(20) DEFAULT NULL,
  `date_livraison_reelle` varchar(20) DEFAULT NULL,
  `construction_progress` int(11) DEFAULT 0,
  `construction_note` text DEFAULT NULL,
  `facture_finale` float DEFAULT NULL,
  `facture_note` text DEFAULT NULL,
  `facture_validee` tinyint(1) DEFAULT 0,
  `montant_verse` float DEFAULT 0,
  `versements` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`versements`)),
  `paiement_complet` tinyint(1) DEFAULT 0,
  PRIMARY KEY (`id`),
  KEY `assigned_agent_id` (`assigned_agent_id`),
  CONSTRAINT `quote_requests_ibfk_1` FOREIGN KEY (`assigned_agent_id`) REFERENCES `users` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=43 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `quote_requests`
--

LOCK TABLES `quote_requests` WRITE;
/*!40000 ALTER TABLE `quote_requests` DISABLE KEYS */;
INSERT INTO `quote_requests` VALUES (1,'acil','0566554455','ashtaxdm@gmail.com','Batna','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-12 18:23:02','2026-04-12 18:25:30',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(2,'acil','0566554455','ashtaxdm@gmail.com','Blida','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,1,'2222-02-22','10:00',1,NULL,'2026-04-12 18:27:55','2026-04-12 18:31:20',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(4,'acil','0566554455','ashtaxdm@gmail.com','Blida','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 10:21:14','2026-04-25 19:15:07',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(5,'acil','0566554455','ashtaxdm@gmail.com','Béchar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,1,'2222-02-22','09:00',1,NULL,'2026-04-13 10:28:18','2026-04-25 19:18:34',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(6,'acil','CCC','ashtaxdm@gmail.com','Béjaïa','mobile','Mobile Medium',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Fen\\u00eatre ouvrante sans rideau\", \"price\": 23000}]',269049000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 12:57:45','2026-04-25 19:18:41',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(8,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Plaque cuisson 4 feux\", \"price\": 45000}, {\"name\": \"R\\u00e9frig\\u00e9rateur 360L\", \"price\": 49000}]',239094000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 14:05:47','2026-04-25 19:17:25',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(9,'acil','0566554455','ashtaxdm@gmail.com','Oum El Bouaghi','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Visite programmee',NULL,NULL,1,'2222-02-22','09:00',1,NULL,'2026-04-14 12:51:28','2026-04-25 19:27:11',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(10,'acil','0566554455','ashtaxdm@gmail.com','Tiaret','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Bloc sanitaire complet\", \"price\": 88000}, {\"name\": \"Cumulus 50L\", \"price\": 25000}, {\"name\": \"Plaque cuisson 4 feux\", \"price\": 45000}, {\"name\": \"R\\u00e9frig\\u00e9rateur 360L\", \"price\": 49000}, {\"name\": \"Habillage ext\\u00e9rieur d\\u00e9coratif\", \"price\": 600000}]',239833000,'Ferme','BONJOUR',NULL,1,'2026-04-23','14:00',1,NULL,'2026-04-14 14:21:49','2026-04-14 14:30:07',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(11,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Porte chambre effet bois\", \"price\": 42000}, {\"name\": \"Barreaudage m\\u00e9tallique basique\", \"price\": 200000}]',239242000,'Paye',NULL,NULL,1,'2222-02-22','16:00',1,NULL,'2026-04-25 19:12:20','2026-05-03 23:12:17',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(12,'acil','0566554455','ashtaxdm@gmail.com','Tébessa','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Fen\\u00eatre ouvrante sans rideau\", \"price\": 23000}, {\"name\": \"Fen\\u00eatre ouvrante avec rideau\", \"price\": 28000}, {\"name\": \"Changement couleur effet bois\", \"price\": 10000}]',239087000,'Visite programmee',NULL,NULL,1,'3333-03-22','11:00',1,NULL,'2026-04-26 11:57:38','2026-05-03 23:08:06',NULL,NULL,NULL,NULL,0,NULL,NULL,'',0,0,NULL,0),(13,'acil','0566554455','ashtaxdm@gmail.com','Djelfa','fixe','Chalet Fixe',30,'habitation','confort','[]',1140000,'Visite programmee','BNJR',NULL,1,'2027-05-23','16:00',1,NULL,'2026-04-26 19:43:47','2026-05-03 23:07:51',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(14,'acil','0566554455','ashtaxdm@gmail.com','Chlef','fixe','Chalet Fixe',10,'habitation','confort','[]',380000,'Contacte',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-26 19:59:40','2026-04-26 20:03:05',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(15,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-27 21:46:27','2026-04-27 21:46:27',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(16,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Livre',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-27 22:55:02','2026-04-30 16:50:32',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(17,'acil','0566554455','ashtaxdm@gmail.com','Tamanrasset','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Barreaudage m\\u00e9tallique basique\", \"price\": 200000}]',239200000,'Ferme',NULL,NULL,1,'2222-02-22','10:00',1,NULL,'2026-04-27 23:01:34','2026-05-03 23:12:34',NULL,NULL,NULL,NULL,46,NULL,NULL,'',1,478400000,'[{\"date\": \"2026-04-28\", \"montant\": 5000000.0, \"note\": \"\", \"created_at\": \"2026-04-28T22:20:54.046684\"}]',1),(28,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',0,'habitation','confort','[{\"name\": \"Porte principale sans rideau\", \"price\": 77000}, {\"name\": \"Porte principale avec rideau\", \"price\": 90000}]',167000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-30 16:54:32','2026-04-30 16:54:32',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(29,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',50,'habitation','confort','[{\"name\": \"Porte principale sans rideau\", \"price\": 77000}, {\"name\": \"Porte principale avec rideau\", \"price\": 90000}]',2067000,'Visite programmee',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-30 16:54:48','2026-04-30 16:58:43',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(30,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante sans rideau\", \"price\": 21000}, {\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}]',239047000,'Contacte',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 10:58:08','2026-05-03 23:09:28',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(31,'acil','0566554455','ashtaxdm@gmail.com','Djelfa','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante sans rideau\", \"price\": 21000}, {\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}]',239047000,'Nouveau','BNJR',NULL,0,NULL,NULL,0,NULL,'2026-05-02 10:59:03','2026-05-02 10:59:03',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(32,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',40,'habitation','confort','[]',1520000,'En construction',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 11:00:12','2026-05-05 01:10:41',8,'2026-05-05','2026-06-28','2026-06-30',17,'OK',1520000,'',1,50000,'[{\"date\": \"2026-05-05\", \"montant\": 50000.0, \"note\": \"\", \"created_at\": \"2026-05-05T01:07:47.865639\"}]',0),(33,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Medium',NULL,'habitation','confort','[{\"name\": \"Moustiquaire 1x1m\", \"price\": 4000}, {\"name\": \"Porte principale sans rideau\", \"price\": 77000}]',269081000,'Visite programmee',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 11:02:11','2026-05-02 13:24:27',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(34,'y','0566554455','y@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:18:47','2026-05-12 23:18:47',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(35,'y','0566554455','y@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:18:57','2026-05-12 23:18:57',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(36,'y','0566554455','y@gmail.com','Béjaïa','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:19:14','2026-05-12 23:19:14',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(37,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:27:13','2026-05-12 23:27:13',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(38,'acil','0566554455','ashtaxdm@gmail.com','Adrar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:27:24','2026-05-12 23:27:24',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(39,'acil','0566554455','ashtaxdm@gmail.com','Adrar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:29:11','2026-05-12 23:29:11',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(40,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:19:21','2026-05-16 15:19:21',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(41,'acil','0566554455','ashtaxdm@gmail.com','Laghouat','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:19:30','2026-05-16 15:19:30',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(42,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:22:55','2026-06-05 23:13:08',8,'2026-05-17','2026-07-24','2026-07-31',0,NULL,NULL,'',1,1500000,'[{\"date\": \"2026-05-17\", \"montant\": 700000.0, \"note\": \"\", \"created_at\": \"2026-05-17T10:07:15.777474\"}]',0);
/*!40000 ALTER TABLE `quote_requests` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `full_name` varchar(150) NOT NULL,
  `email` varchar(150) NOT NULL,
  `phone` varchar(30) DEFAULT NULL,
  `password_hash` varchar(255) NOT NULL,
  `role` enum('admin','agent','client') NOT NULL,
  `account_status` varchar(20) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Administrateur Chalet Mobile','admin@chaletmobile.dz',NULL,'scrypt:32768:8:1$5HNq6maGnGSVurCO$48a684eda33c193a22623d6ea4ae860f0d05a00b31ce6e87a63462382234e2a1248cd85f0349957bd8f0806f6d4f2c3cfa5cd1e588f5ac63bac5a71e8dc39e3f','admin','approved','2026-04-12 18:18:43'),(2,'y','y@gmail.com','0566554455','scrypt:32768:8:1$jgDRYekGjAHKruhs$75859e86bbb3c9d7920799190755cc8810235e05730db72e85b05d7ef18d329876db6174335e82a8c6e99853960141a5df2b91737cf991eab46801d06acf6cf9','agent','approved','2026-04-12 18:20:52'),(3,'acil','ashtaxdm@gmail.com','0566554455','scrypt:32768:8:1$aSfYgewd0sEin4ko$f5b3fbbde4b8bb5b0adafeea776e133d22dd8aefc6227651a1e040dd198b5fb1886d990ba3e99c1ca083edc4b2ef977943eb4dc89c8d02861a0194f1d3eb7552','client','approved','2026-04-12 18:22:00'),(4,'ACILLL','a@gmail.com','0566556677','scrypt:32768:8:1$3ivzyt0xZWqi4bJv$a59c47459e76baf553372c0eba6a13f6ab231d9da34e9204038759058aa5a7e323e1ad961c8cc38fca1dc6c8cbc8d473d784feaa64332207f65b6f61060a8c18','agent','approved','2026-04-14 14:24:28'),(9,'amina','amina@gmail.com','0666718306','scrypt:32768:8:1$650WRS0yMGl4Cqaf$27aec1f18a57a2d2ac7e77f8471e127817f9d3e4ea1a2ce082d7565d4bad1fd7826612e22faf69d03ed781aff2651a538d6b8519520d2e904bdbd5385a5bb03d','agent','pending','2026-05-16 15:13:32');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-07 16:47:31
