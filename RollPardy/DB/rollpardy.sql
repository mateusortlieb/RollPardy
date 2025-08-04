-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Tempo de geração: 14/06/2025 às 02:21
-- Versão do servidor: 10.4.32-MariaDB
-- Versão do PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Banco de dados: `rollpardy`
--

-- --------------------------------------------------------

--
-- Estrutura para tabela `comentario`
--

CREATE TABLE `comentario` (
  `idcom` int(11) NOT NULL,
  `idusu` int(11) NOT NULL,
  `conteudo` text NOT NULL,
  `data` date NOT NULL,
  `idpost` int(11) NOT NULL,
  `imagem_path` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `comentario`
--

INSERT INTO `comentario` (`idcom`, `idusu`, `conteudo`, `data`, `idpost`, `imagem_path`) VALUES
(1, 2, 'aoaoaoao', '2025-06-09', 1, NULL),
(2, 2, 'teste 22', '2025-06-09', 1, NULL),
(3, 2, 'CINEMA', '2025-06-09', 2, NULL),
(4, 2, 'TESYE ADIASOIDKSAJLDSA', '2025-06-09', 3, NULL),
(5, 2, 'NHAHIHIHI', '2025-06-09', 4, NULL),
(6, 2, 'penis', '2025-06-09', 4, NULL),
(7, 2, 'teste de costas', '2025-06-09', 5, NULL),
(8, 2, 'asdasd', '2025-06-12', 6, NULL);

-- --------------------------------------------------------

--
-- Estrutura para tabela `convite`
--

CREATE TABLE `convite` (
  `idconv` int(11) NOT NULL,
  `idusu remetente` int(11) NOT NULL,
  `idusu destinatario` int(11) NOT NULL,
  `idmesa` int(11) NOT NULL,
  `dataenvio` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `mesas`
--

CREATE TABLE `mesas` (
  `idmesa` int(11) NOT NULL,
  `idusu` int(11) NOT NULL,
  `nome` varchar(100) NOT NULL,
  `sistema` varchar(100) NOT NULL,
  `resumo` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `mesas`
--

INSERT INTO `mesas` (`idmesa`, `idusu`, `nome`, `sistema`, `resumo`) VALUES
(1, 1, 'MESA BASE', 'D&D', 'Todas os personagens tem de base, essa mesa'),
(3, 2, 'aoaoaoao', 'um de teste', 'testes demais socorro');

-- --------------------------------------------------------

--
-- Estrutura para tabela `personagem`
--

CREATE TABLE `personagem` (
  `idper` int(11) NOT NULL,
  `idusu` int(11) NOT NULL,
  `idmesa` int(11) NOT NULL,
  `nome` varchar(100) NOT NULL,
  `descricao` text NOT NULL,
  `historia` text NOT NULL,
  `ficha` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `personagem`
--

INSERT INTO `personagem` (`idper`, `idusu`, `idmesa`, `nome`, `descricao`, `historia`, `ficha`) VALUES
(3, 2, 3, 'asd', 'asdasd', 'asd', 'asd'),
(5, 3, 3, 'gostosin', 'pegador', 'gosta de pegar', 'adora pegar copos');

-- --------------------------------------------------------

--
-- Estrutura para tabela `postagem`
--

CREATE TABLE `postagem` (
  `idpost` int(11) NOT NULL,
  `idusu` int(11) NOT NULL,
  `idmesa` int(11) NOT NULL,
  `conteudo` text NOT NULL,
  `data` date NOT NULL,
  `imagem_path` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `postagem`
--

INSERT INTO `postagem` (`idpost`, `idusu`, `idmesa`, `conteudo`, `data`, `imagem_path`) VALUES
(1, 2, 3, 'Eu pipi', '2025-06-09', NULL),
(2, 2, 3, 'kakakakakakakkakaka', '2025-06-09', NULL),
(3, 2, 3, 'TESTE 222', '2025-06-09', NULL),
(4, 2, 3, 'TESTE DA SILVA', '2025-06-09', NULL),
(5, 2, 3, 'teste de freitas', '2025-06-09', NULL),
(6, 2, 3, 'xixi', '2025-06-12', NULL),
(7, 2, 3, 'blublu', '2025-06-12', 'imagens/post_2_1749770910.jpg'),
(8, 2, 3, 'pebolim', '2025-06-12', 'imagens/post_2_1749770940.jpg'),
(9, 2, 3, 'minha cara', '2025-06-12', 'imagens/post_2_1749770966.jpg'),
(10, 1, 1, 'teste ', '2025-06-12', 'imagens/post_1_1749771009.jpg'),
(11, 1, 1, 'sadasd', '2025-06-12', 'imagens/post_1_1749771029.jpg'),
(12, 1, 1, 'asdasdasd', '2025-06-12', 'imagens/post_1_1749779374.jpg');

-- --------------------------------------------------------

--
-- Estrutura para tabela `usuario`
--

CREATE TABLE `usuario` (
  `idusu` int(11) NOT NULL,
  `email` varchar(100) NOT NULL,
  `nome` varchar(100) NOT NULL,
  `senha` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Despejando dados para a tabela `usuario`
--

INSERT INTO `usuario` (`idusu`, `email`, `nome`, `senha`) VALUES
(1, 'mateusortlieb@gmail.com', 'Mateus Derkacz Ortlieb', 'Leticio29'),
(2, 'a', 'a', 'a'),
(3, 'oi@', 'josiney', '6996');

--
-- Índices para tabelas despejadas
--

--
-- Índices de tabela `comentario`
--
ALTER TABLE `comentario`
  ADD PRIMARY KEY (`idcom`),
  ADD KEY `qwe` (`idusu`),
  ADD KEY `fk_post_comentario` (`idpost`);

--
-- Índices de tabela `convite`
--
ALTER TABLE `convite`
  ADD PRIMARY KEY (`idconv`),
  ADD KEY `asv` (`idusu remetente`),
  ADD KEY `asc` (`idusu destinatario`),
  ADD KEY `mesa` (`idmesa`);

--
-- Índices de tabela `mesas`
--
ALTER TABLE `mesas`
  ADD PRIMARY KEY (`idmesa`),
  ADD KEY `fk de usuario` (`idusu`);

--
-- Índices de tabela `personagem`
--
ALTER TABLE `personagem`
  ADD PRIMARY KEY (`idper`),
  ADD KEY `fkusu` (`idusu`),
  ADD KEY `idmesa` (`idmesa`);

--
-- Índices de tabela `postagem`
--
ALTER TABLE `postagem`
  ADD PRIMARY KEY (`idpost`),
  ADD KEY `kjk` (`idusu`),
  ADD KEY `uhj` (`idmesa`);

--
-- Índices de tabela `usuario`
--
ALTER TABLE `usuario`
  ADD PRIMARY KEY (`idusu`);

--
-- AUTO_INCREMENT para tabelas despejadas
--

--
-- AUTO_INCREMENT de tabela `comentario`
--
ALTER TABLE `comentario`
  MODIFY `idcom` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT de tabela `convite`
--
ALTER TABLE `convite`
  MODIFY `idconv` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `mesas`
--
ALTER TABLE `mesas`
  MODIFY `idmesa` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de tabela `personagem`
--
ALTER TABLE `personagem`
  MODIFY `idper` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT de tabela `postagem`
--
ALTER TABLE `postagem`
  MODIFY `idpost` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT de tabela `usuario`
--
ALTER TABLE `usuario`
  MODIFY `idusu` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Restrições para tabelas despejadas
--

--
-- Restrições para tabelas `comentario`
--
ALTER TABLE `comentario`
  ADD CONSTRAINT `fk_post_comentario` FOREIGN KEY (`idpost`) REFERENCES `postagem` (`idpost`),
  ADD CONSTRAINT `qwe` FOREIGN KEY (`idusu`) REFERENCES `usuario` (`idusu`);

--
-- Restrições para tabelas `convite`
--
ALTER TABLE `convite`
  ADD CONSTRAINT `asc` FOREIGN KEY (`idusu destinatario`) REFERENCES `usuario` (`idusu`),
  ADD CONSTRAINT `asv` FOREIGN KEY (`idusu remetente`) REFERENCES `usuario` (`idusu`),
  ADD CONSTRAINT `mesa` FOREIGN KEY (`idmesa`) REFERENCES `mesas` (`idmesa`);

--
-- Restrições para tabelas `mesas`
--
ALTER TABLE `mesas`
  ADD CONSTRAINT `fk de usuario` FOREIGN KEY (`idusu`) REFERENCES `usuario` (`idusu`);

--
-- Restrições para tabelas `personagem`
--
ALTER TABLE `personagem`
  ADD CONSTRAINT `fkusu` FOREIGN KEY (`idusu`) REFERENCES `usuario` (`idusu`),
  ADD CONSTRAINT `personagem_ibfk_1` FOREIGN KEY (`idmesa`) REFERENCES `mesas` (`idmesa`);

--
-- Restrições para tabelas `postagem`
--
ALTER TABLE `postagem`
  ADD CONSTRAINT `kjk` FOREIGN KEY (`idusu`) REFERENCES `usuario` (`idusu`),
  ADD CONSTRAINT `uhj` FOREIGN KEY (`idmesa`) REFERENCES `mesas` (`idmesa`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
