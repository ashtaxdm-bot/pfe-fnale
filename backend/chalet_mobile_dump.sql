-- MariaDB dump 10.19  Distrib 10.4.32-MariaDB, for Win64 (AMD64)
--
-- Host: 127.0.0.1    Database: chalet_mobile_db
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
-- Table structure for table `catalog_models`
--

DROP TABLE IF EXISTS `catalog_models`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `catalog_models` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `slug` varchar(60) NOT NULL,
  `name` varchar(150) NOT NULL,
  `size_m2` varchar(20) DEFAULT NULL,
  `base_price` int(11) NOT NULL,
  `type` varchar(50) DEFAULT NULL,
  `image` varchar(255) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `rooms` int(11) DEFAULT NULL,
  `bathrooms` int(11) DEFAULT NULL,
  `rating` float DEFAULT NULL,
  `tags` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`tags`)),
  `active` tinyint(1) NOT NULL,
  `sort_order` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `slug` (`slug`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `catalog_models`
--

LOCK TABLES `catalog_models` WRITE;
/*!40000 ALTER TABLE `catalog_models` DISABLE KEYS */;
INSERT INTO `catalog_models` VALUES (1,'compact','Chalet Compact','40m²',135,'habitation','/shared/images/wh_compact.jpeg','Idéal pour une personne seule ou un jeune couple. Compact et fonctionnel.',1,1,4.6,'[\"\\u00e9conomique\", \"studio\", \"solo\", \"couple\"]',1,0,'2026-06-14 18:34:36'),(2,'classique','Chalet Classique','60m²',180,'habitation','/shared/images/wh_collection.jpeg','Le meilleur rapport qualité-prix. Parfait pour une petite famille.',2,1,4.8,'[\"standard\", \"couple\", \"famille\"]',1,1,'2026-06-14 18:34:36'),(3,'mer','Chalet Bord de Mer','55m²',269,'vacances','/shared/images/wh_mer.jpeg','Design côtier moderne. Idéal pour la location saisonnière au bord de mer.',2,1,4.9,'[\"mer\", \"tourisme\", \"\\u00e9t\\u00e9\", \"location\"]',1,2,'2026-06-14 18:34:36'),(4,'familial','Chalet Familial','80m²',315,'habitation','/shared/images/wh_collection2.jpeg','Grand espace pour toute la famille. 3 chambres avec double salle de bain.',3,2,4.7,'[\"famille\", \"spacieux\", \"enfants\"]',1,3,'2026-06-14 18:34:36'),(5,'luxe','Chalet Luxe Montagne','100m²',450,'vacances','/shared/images/wh_luxe.jpeg','Le summum du confort. Finitions premium, salon panoramique, tout équipé.',4,2,5,'[\"luxe\", \"premium\", \"montagne\", \"4 \\u00e9toiles\"]',1,4,'2026-06-14 18:34:36'),(6,'bureau','Bureau Modulaire Pro','50m²',220,'bureau','/shared/images/wh_bureaux.jpeg','Espace professionnel clé en main. Open space + bureau privé + salle de réunion.',0,1,4.7,'[\"bureau\", \"commerce\", \"startup\", \"pro\"]',1,5,'2026-06-14 18:34:36');
/*!40000 ALTER TABLE `catalog_models` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `catalog_options`
--

DROP TABLE IF EXISTS `catalog_options`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `catalog_options` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  `price` int(11) NOT NULL,
  `category` varchar(80) DEFAULT NULL,
  `description` text DEFAULT NULL,
  `image` varchar(255) DEFAULT NULL,
  `active` tinyint(1) NOT NULL,
  `sort_order` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `catalog_options`
--

LOCK TABLES `catalog_options` WRITE;
/*!40000 ALTER TABLE `catalog_options` DISABLE KEYS */;
INSERT INTO `catalog_options` VALUES (1,'Fenêtre coulissante sans rideau',21000,'Fenêtres','Ouverture moderne avec finition simple.','/shared/images/fenetre-coulissante-sans-rideau.jpg',1,0,'2026-06-14 18:34:36'),(2,'Fenêtre coulissante avec rideau',26000,'Fenêtres','Confort visuel et meilleure intimité.','/shared/images/fenetre-coulissante-avec-rideau.jpg',1,1,'2026-06-14 18:34:36'),(3,'Fenêtre ouvrante sans rideau',23000,'Fenêtres','Aération pratique et design épuré.','/shared/images/fenetre-ouvrante-sans-rideau.jpg',1,2,'2026-06-14 18:34:36'),(4,'Fenêtre ouvrante avec rideau',28000,'Fenêtres','Finition élégante avec habillage intérieur.','/shared/images/fenetre-ouvrante-avec-rideau.png',1,3,'2026-06-14 18:34:36'),(5,'Changement couleur effet bois',10000,'Fenêtres','Aspect bois plus chaleureux et premium.','/shared/images/changement-couleur-effet-bois.png',1,4,'2026-06-14 18:34:36'),(6,'Moustiquaire 1x1m',4000,'Fenêtres','Protection simple contre les insectes.','/shared/images/moustiquaire-1x1.jpg',1,5,'2026-06-14 18:34:36'),(7,'Porte principale sans rideau',77000,'Portes','Entrée sobre et résistante.','/shared/images/porte-principale-sans-rideau',1,6,'2026-06-14 18:34:36'),(8,'Porte principale avec rideau',90000,'Portes','Version plus confortable avec finition rideau.','/shared/images/porte-principale-avec-rideau.jpg',1,7,'2026-06-14 18:34:36'),(9,'Porte chambre effet bois',42000,'Portes','Style chaleureux pour l’intérieur.','/shared/images/porte-chambre-effet-bois.jpg',1,8,'2026-06-14 18:34:36'),(10,'Barreaudage métallique basique',200000,'Sécurité','Protection essentielle pour ouvertures.','/shared/images/barreaudage-metallique-basique.jpg',1,9,'2026-06-14 18:34:36'),(11,'Barreaudage acier renforcé',180000,'Sécurité','Niveau de sécurité supérieur et durable.','/shared/images/barreaudage-acier-renforce.jpg',1,10,'2026-06-14 18:34:36'),(12,'Bloc sanitaire complet',88000,'Sanitaire','Installation pratique et prête à l’usage.','/shared/images/bloc-sanitaire-complet.jpg',1,11,'2026-06-14 18:34:36'),(13,'Cumulus 50L',25000,'Sanitaire','Eau chaude adaptée à un usage quotidien.','/shared/images/cumulus.jpg',1,12,'2026-06-14 18:34:36'),(14,'Climatiseur 12000 BTU',75000,'Électroménager & Confort','Confort thermique pour un espace plus grand.','/shared/images/climatiseur-12000-btu.webp',1,13,'2026-06-14 18:34:36'),(15,'Climatiseur 9000 BTU',65000,'Électroménager & Confort','Solution compacte et efficace.','/shared/images/climatiseur-9000-btu.jpg',1,14,'2026-06-14 18:34:36'),(16,'Bain d\'huile 13 éléments',11000,'Électroménager & Confort','Chauffage d’appoint pratique et mobile.','/shared/images/bain-huile-13-elements.jpg',1,15,'2026-06-14 18:34:36'),(17,'TV 43 pouces',30000,'Électroménager & Confort','Équipement multimédia pour plus de confort.','/shared/images/tv-43-pouces.jpg',1,16,'2026-06-14 18:34:36'),(18,'Plaque cuisson 4 feux',45000,'Électroménager & Confort','Cuisine plus pratique au quotidien.','/shared/images/plaque-cuisson-4-feux.jpg',1,17,'2026-06-14 18:34:36'),(19,'Réfrigérateur 360L',49000,'Électroménager & Confort','Capacité confortable pour un usage prolongé.','/shared/images/refrigerateur-360l.jpg',1,18,'2026-06-14 18:34:36'),(20,'Micro-ondes',20000,'Électroménager & Confort','Pratique pour réchauffer rapidement.','/shared/images/micro-ondes.jpg',1,19,'2026-06-14 18:34:36'),(21,'Plancher panneaux 18mm',2600,'Finitions','Base solide pour la finition intérieure.','/shared/images/plancher-panneaux-18mm.png',1,20,'2026-06-14 18:34:36'),(22,'Revêtement sol Jerflex',1600,'Finitions','Finition moderne et facile d’entretien.','/shared/images/revetement-sol-jerflex.jpg',1,21,'2026-06-14 18:34:36'),(23,'Casquette métallique',50000,'Finitions','Protection supplémentaire en façade extérieure.','/shared/images/casquette-metallique.jpg',1,22,'2026-06-14 18:34:36'),(24,'Habillage extérieur décoratif',600000,'Finitions','Aspect extérieur plus premium et attractif.','/shared/images/habillage-exterieur-decoratif.jpg',1,23,'2026-06-14 18:34:36');
/*!40000 ALTER TABLE `catalog_options` ENABLE KEYS */;
UNLOCK TABLES;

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
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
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
) ENGINE=InnoDB AUTO_INCREMENT=44 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `quote_requests`
--

LOCK TABLES `quote_requests` WRITE;
/*!40000 ALTER TABLE `quote_requests` DISABLE KEYS */;
INSERT INTO `quote_requests` VALUES (1,'acil','0566554455','ashtaxdm@gmail.com','Batna','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-12 18:23:02','2026-04-12 18:25:30',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(2,'acil','0566554455','ashtaxdm@gmail.com','Blida','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,1,'2222-02-22','10:00',1,NULL,'2026-04-12 18:27:55','2026-04-12 18:31:20',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(4,'acil','0566554455','ashtaxdm@gmail.com','Blida','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 10:21:14','2026-04-25 19:15:07',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(5,'acil','0566554455','ashtaxdm@gmail.com','Béchar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Ferme',NULL,NULL,1,'2222-02-22','09:00',1,NULL,'2026-04-13 10:28:18','2026-04-25 19:18:34',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(6,'acil','CCC','ashtaxdm@gmail.com','Béjaïa','mobile','Mobile Medium',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Fen\\u00eatre ouvrante sans rideau\", \"price\": 23000}]',269049000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 12:57:45','2026-04-25 19:18:41',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(8,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Plaque cuisson 4 feux\", \"price\": 45000}, {\"name\": \"R\\u00e9frig\\u00e9rateur 360L\", \"price\": 49000}]',239094000,'Ferme',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-13 14:05:47','2026-04-25 19:17:25',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(9,'acil','0566554455','ashtaxdm@gmail.com','Oum El Bouaghi','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Visite programmee',NULL,NULL,1,'2222-02-22','09:00',1,NULL,'2026-04-14 12:51:28','2026-04-25 19:27:11',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(10,'acil','0566554455','ashtaxdm@gmail.com','Tiaret','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Bloc sanitaire complet\", \"price\": 88000}, {\"name\": \"Cumulus 50L\", \"price\": 25000}, {\"name\": \"Plaque cuisson 4 feux\", \"price\": 45000}, {\"name\": \"R\\u00e9frig\\u00e9rateur 360L\", \"price\": 49000}, {\"name\": \"Habillage ext\\u00e9rieur d\\u00e9coratif\", \"price\": 600000}]',239833000,'Ferme','BONJOUR',NULL,1,'2026-04-23','14:00',1,NULL,'2026-04-14 14:21:49','2026-04-14 14:30:07',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(11,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Porte chambre effet bois\", \"price\": 42000}, {\"name\": \"Barreaudage m\\u00e9tallique basique\", \"price\": 200000}]',239242000,'Paye',NULL,NULL,1,'2222-02-22','16:00',1,NULL,'2026-04-25 19:12:20','2026-05-03 23:12:17',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(12,'acil','0566554455','ashtaxdm@gmail.com','Tébessa','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}, {\"name\": \"Fen\\u00eatre ouvrante sans rideau\", \"price\": 23000}, {\"name\": \"Fen\\u00eatre ouvrante avec rideau\", \"price\": 28000}, {\"name\": \"Changement couleur effet bois\", \"price\": 10000}]',239087000,'Visite programmee',NULL,NULL,1,'3333-03-22','11:00',1,NULL,'2026-04-26 11:57:38','2026-05-03 23:08:06',NULL,NULL,NULL,NULL,0,NULL,NULL,'',0,0,NULL,0),(13,'acil','0566554455','ashtaxdm@gmail.com','Djelfa','fixe','Chalet Fixe',30,'habitation','confort','[]',1140000,'Visite programmee','BNJR',NULL,1,'2027-05-23','16:00',1,NULL,'2026-04-26 19:43:47','2026-05-03 23:07:51',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(14,'acil','0566554455','ashtaxdm@gmail.com','Chlef','fixe','Chalet Fixe',10,'habitation','confort','[]',380000,'Contacte',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-26 19:59:40','2026-04-26 20:03:05',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(15,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-27 21:46:27','2026-04-27 21:46:27',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(16,'acil','0566554455','ashtaxdm@gmail.com','Chlef','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Livre',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-27 22:55:02','2026-04-30 16:50:32',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(17,'acil','0566554455','ashtaxdm@gmail.com','Tamanrasset','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Barreaudage m\\u00e9tallique basique\", \"price\": 200000}]',239200000,'Ferme',NULL,NULL,1,'2222-02-22','10:00',1,NULL,'2026-04-27 23:01:34','2026-05-03 23:12:34',NULL,NULL,NULL,NULL,46,NULL,NULL,'',1,478400000,'[{\"date\": \"2026-04-28\", \"montant\": 5000000.0, \"note\": \"\", \"created_at\": \"2026-04-28T22:20:54.046684\"}]',1),(28,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',0,'habitation','confort','[{\"name\": \"Porte principale sans rideau\", \"price\": 77000}, {\"name\": \"Porte principale avec rideau\", \"price\": 90000}]',167000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-30 16:54:32','2026-04-30 16:54:32',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(29,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',50,'habitation','confort','[{\"name\": \"Porte principale sans rideau\", \"price\": 77000}, {\"name\": \"Porte principale avec rideau\", \"price\": 90000}]',2067000,'Visite programmee',NULL,NULL,0,NULL,NULL,0,NULL,'2026-04-30 16:54:48','2026-04-30 16:58:43',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(30,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante sans rideau\", \"price\": 21000}, {\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}]',239047000,'Contacte',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 10:58:08','2026-05-03 23:09:28',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(31,'acil','0566554455','ashtaxdm@gmail.com','Djelfa','mobile','Mobile Basic',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre coulissante sans rideau\", \"price\": 21000}, {\"name\": \"Fen\\u00eatre coulissante avec rideau\", \"price\": 26000}]',239047000,'Nouveau','BNJR',NULL,0,NULL,NULL,0,NULL,'2026-05-02 10:59:03','2026-05-02 10:59:03',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(32,'acil','0566554455','ashtaxdm@gmail.com','Biskra','fixe','Chalet Fixe',40,'habitation','confort','[]',1520000,'En construction',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 11:00:12','2026-05-05 01:10:41',8,'2026-05-05','2026-06-28','2026-06-30',17,'OK',1520000,'',1,50000,'[{\"date\": \"2026-05-05\", \"montant\": 50000.0, \"note\": \"\", \"created_at\": \"2026-05-05T01:07:47.865639\"}]',0),(33,'acil','0566554455','ashtaxdm@gmail.com','Biskra','mobile','Mobile Medium',NULL,'habitation','confort','[{\"name\": \"Moustiquaire 1x1m\", \"price\": 4000}, {\"name\": \"Porte principale sans rideau\", \"price\": 77000}]',269081000,'Visite programmee',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-02 11:02:11','2026-05-02 13:24:27',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(34,'y','0566554455','y@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:18:47','2026-05-12 23:18:47',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(35,'y','0566554455','y@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:18:57','2026-05-12 23:18:57',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(36,'y','0566554455','y@gmail.com','Béjaïa','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:19:14','2026-05-12 23:19:14',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(37,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:27:13','2026-05-12 23:27:13',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(38,'acil','0566554455','ashtaxdm@gmail.com','Adrar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:27:24','2026-05-12 23:27:24',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(39,'acil','0566554455','ashtaxdm@gmail.com','Adrar','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-12 23:29:11','2026-05-12 23:29:11',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(40,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:19:21','2026-05-16 15:19:21',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(41,'acil','0566554455','ashtaxdm@gmail.com','Laghouat','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:19:30','2026-05-16 15:19:30',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0),(42,'acil','0566554455','ashtaxdm@gmail.com','','mobile','Mobile Basic',NULL,'habitation','confort','[]',239000000,'Nouveau',NULL,NULL,0,NULL,NULL,0,NULL,'2026-05-16 15:22:55','2026-06-05 23:13:08',8,'2026-05-17','2026-07-24','2026-07-31',0,NULL,NULL,'',1,1500000,'[{\"date\": \"2026-05-17\", \"montant\": 700000.0, \"note\": \"\", \"created_at\": \"2026-05-17T10:07:15.777474\"}]',0),(43,'Youcef','0667284306','you@gmail.com','Laghouat','mobile','Mobile Medium',NULL,'habitation','confort','[{\"name\": \"Fen\\u00eatre ouvrante avec rideau\", \"price\": 28000}, {\"name\": \"Barreaudage acier renforc\\u00e9\", \"price\": 180000}, {\"name\": \"Bloc sanitaire complet\", \"price\": 88000}, {\"name\": \"Cumulus 50L\", \"price\": 25000}]',269321000,'En attente',NULL,NULL,1,'2026-06-17','09:00',0,NULL,'2026-06-14 19:13:39','2026-06-14 19:13:47',NULL,NULL,NULL,NULL,0,NULL,NULL,NULL,0,0,NULL,0);
/*!40000 ALTER TABLE `quote_requests` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `testimonials`
--

DROP TABLE IF EXISTS `testimonials`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `testimonials` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(120) NOT NULL,
  `role` varchar(80) DEFAULT NULL,
  `text` text NOT NULL,
  `rating` int(11) DEFAULT NULL,
  `date` varchar(40) DEFAULT NULL,
  `active` tinyint(1) NOT NULL,
  `sort_order` int(11) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `testimonials`
--

LOCK TABLES `testimonials` WRITE;
/*!40000 ALTER TABLE `testimonials` DISABLE KEYS */;
INSERT INTO `testimonials` VALUES (1,'Sonia B.','Cliente','Nous avons trouvé rapidement le chalet adapté à notre famille. Le processus était clair, fluide et rassurant.',5,'Mars 2026',1,0,'2026-06-14 18:34:36'),(2,'Karim M.','Investisseur','J\'ai pu investir dans un chalet moderne avec un excellent accompagnement. Très bonne expérience du début à la fin.',5,'Fév. 2026',1,1,'2026-06-14 18:34:36'),(3,'Nadia A.','Propriétaire','Design moderne, service sérieux et réponse rapide. Je recommande vraiment Chalet Mobile.',4,'Janv. 2026',1,2,'2026-06-14 18:34:36');
/*!40000 ALTER TABLE `testimonials` ENABLE KEYS */;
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
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'Administrateur Chalet Mobile','admin@chaletmobile.dz',NULL,'scrypt:32768:8:1$qDbQBLCWZ3mikIKA$d3373954734bef9249f5267b2e077728de406d0da49bf347143e274a73cc58c6634124d5b24cc3c36c84e292f0795fa994caaa009ba1ee809079c33514c9b4e1','admin','approved','2026-04-12 18:18:43'),(2,'y','y@gmail.com','0566554455','scrypt:32768:8:1$jgDRYekGjAHKruhs$75859e86bbb3c9d7920799190755cc8810235e05730db72e85b05d7ef18d329876db6174335e82a8c6e99853960141a5df2b91737cf991eab46801d06acf6cf9','agent','approved','2026-04-12 18:20:52'),(3,'acil','ashtaxdm@gmail.com','0566554455','scrypt:32768:8:1$aSfYgewd0sEin4ko$f5b3fbbde4b8bb5b0adafeea776e133d22dd8aefc6227651a1e040dd198b5fb1886d990ba3e99c1ca083edc4b2ef977943eb4dc89c8d02861a0194f1d3eb7552','client','approved','2026-04-12 18:22:00'),(4,'ACILLL','a@gmail.com','0566556677','scrypt:32768:8:1$3ivzyt0xZWqi4bJv$a59c47459e76baf553372c0eba6a13f6ab231d9da34e9204038759058aa5a7e323e1ad961c8cc38fca1dc6c8cbc8d473d784feaa64332207f65b6f61060a8c18','agent','approved','2026-04-14 14:24:28'),(9,'amina','amina@gmail.com','0666718306','scrypt:32768:8:1$650WRS0yMGl4Cqaf$27aec1f18a57a2d2ac7e77f8471e127817f9d3e4ea1a2ce082d7565d4bad1fd7826612e22faf69d03ed781aff2651a538d6b8519520d2e904bdbd5385a5bb03d','agent','pending','2026-05-16 15:13:32'),(10,'Agent Commercial','agent@chaletmobile.dz','0550000001','scrypt:32768:8:1$43u6ZAA3EcCtPfdG$0fd828932e298241ccdfd0d058269c12ba6d24d1cbdf03bbaf8cf149ec80e81619100946d0795f8756b8f2f945a74e75d84a1d02925b6883e31b91e3675eabac','agent','approved','2026-06-14 18:19:32'),(11,'Mehdi','mehdibch.dev@gmail.com','0667284306','scrypt:32768:8:1$rzbM8fZHfImyh4LO$0ac96e6e95c80a7cf740095f0de41c39d8b8be64d09083ab492fac4c00f3b21d06f9262d86d271811a72f5bd4477aba036cd59ec191a30736f6fff05773733cf','agent','pending','2026-06-14 19:00:51'),(12,'Mehdi','mehdibch.devcc@gmail.com','0667284306','scrypt:32768:8:1$abNYefgVbzmhgoKS$a3f9d1fcf13ca0eda39bcc9c6099de77f20c782e1d542c7c639d3298635ff9d57a3ffbab49b053e65ad4345b18ecb7d0a4ec9240b2a06c06a92134bf819419d3','agent','pending','2026-06-14 19:01:27'),(13,'Youcef','you@gmail.com','0667284306','scrypt:32768:8:1$oYJokYBeoiZhY6oT$504de1f39fe137e67e8a19b3b5efd7c3cb83d83161d84e1f3c725c542a596983f99953463b502790e75bc2d6928750e6a1973ff16529883a2ce6079405fbd705','client','approved','2026-06-14 19:11:46');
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

-- Dump completed on 2026-06-14 20:15:11
