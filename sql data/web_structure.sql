/*
 Navicat Premium Data Transfer

 Source Server         : yywebsite
 Source Server Type    : MySQL
 Source Server Version : 100328
 Source Host           : 118.31.165.150:3306
 Source Schema         : web

 Target Server Type    : MySQL
 Target Server Version : 100328
 File Encoding         : 65001

 Date: 14/12/2023 12:59:23
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for answers
-- ----------------------------
DROP TABLE IF EXISTS `answers`;
CREATE TABLE `answers`  (
  `answer_id` int(6) NOT NULL AUTO_INCREMENT COMMENT '回答id',
  `question_id` int(6) NOT NULL COMMENT '回答对应的问题id',
  `user_id` varchar(12) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '回答对应的学生id',
  `content` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '内容',
  `release_time` datetime(0) NOT NULL DEFAULT current_timestamp(0) COMMENT '发布时间',
  `update_time` datetime(0) NOT NULL DEFAULT current_timestamp(0) COMMENT '最后更新时间',
  `score` int(6) NOT NULL DEFAULT 0 COMMENT '回答的分数',
  `show_times` int(6) NULL DEFAULT 0 COMMENT '查看数',
  `submit_times` int(255) NOT NULL DEFAULT 0 COMMENT '提交次数',
  PRIMARY KEY (`answer_id`) USING BTREE,
  INDEX `fk_ans_q`(`question_id`) USING BTREE,
  CONSTRAINT `fk_ans_q` FOREIGN KEY (`question_id`) REFERENCES `question` (`question_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 5357 CHARACTER SET = utf8 COLLATE = utf8_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for code
-- ----------------------------
DROP TABLE IF EXISTS `code`;
CREATE TABLE `code`  (
  `code_id` int(6) NOT NULL AUTO_INCREMENT,
  `question_id` int(6) NOT NULL,
  `code` text CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_520_ci NOT NULL,
  PRIMARY KEY (`code_id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for copy_check
-- ----------------------------
DROP TABLE IF EXISTS `copy_check`;
CREATE TABLE `copy_check`  (
  `question_id` int(11) NOT NULL COMMENT '问题',
  `answer_id1` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '用户1',
  `answer_id2` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '用户2',
  `similarity` float NOT NULL COMMENT '相似度',
  `user_id1` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL DEFAULT NULL,
  `user_id2` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL DEFAULT NULL,
  PRIMARY KEY (`question_id`, `answer_id1`, `answer_id2`) USING BTREE,
  CONSTRAINT `fk_copycheck_q` FOREIGN KEY (`question_id`) REFERENCES `question` (`question_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for errs
-- ----------------------------
DROP TABLE IF EXISTS `errs`;
CREATE TABLE `errs`  (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `content` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL,
  `update_time` datetime(0) NULL DEFAULT NULL,
  `create_time` datetime(0) NULL DEFAULT NULL,
  `user_id` varchar(12) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL,
  `question_id` int(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3352 CHARACTER SET = utf8 COLLATE = utf8_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for img
-- ----------------------------
DROP TABLE IF EXISTS `img`;
CREATE TABLE `img`  (
  `img_id` int(11) NOT NULL AUTO_INCREMENT,
  `question_id` int(11) NULL DEFAULT NULL,
  `url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_520_ci NULL DEFAULT NULL,
  PRIMARY KEY (`img_id`) USING BTREE,
  INDEX `ques`(`question_id`) USING BTREE,
  CONSTRAINT `ques` FOREIGN KEY (`question_id`) REFERENCES `question` (`question_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 29 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for question
-- ----------------------------
DROP TABLE IF EXISTS `question`;
CREATE TABLE `question`  (
  `question_id` int(6) NOT NULL AUTO_INCREMENT COMMENT '实验id',
  `title` varchar(40) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '实验标题',
  `content` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '实验内容',
  `user_id` varchar(12) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '作者',
  `release_time` datetime(0) NOT NULL COMMENT '实验创建时间（默认：当前时间）',
  `update_time` datetime(0) NOT NULL COMMENT '实验最后一次更新时间（默认：当前时间）',
  `img` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '实验效果图片',
  `html` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '实验比对html',
  `display` tinyint(1) UNSIGNED ZEROFILL NULL DEFAULT 0 COMMENT '实验查看方式：0默认图片，1为Iframe',
  `example` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '实验模板HTML',
  `description` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '实验说明的文字',
  `checkcode` text CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '检测代码',
  `ddl` datetime(0) NULL DEFAULT NULL COMMENT '实验截止日期',
  `show_time` datetime(0) NULL DEFAULT NULL COMMENT '答案展示时间',
  `show` smallint(10) NOT NULL DEFAULT 1 COMMENT '是否显示问题',
  `type` tinyint(2) NOT NULL DEFAULT 0 COMMENT '实验类型：0是html&css实验、1是JS实验',
  PRIMARY KEY (`question_id`) USING BTREE,
  INDEX `fk_article_user`(`user_id`) USING BTREE,
  CONSTRAINT `question_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE = InnoDB AUTO_INCREMENT = 45 CHARACTER SET = utf8 COLLATE = utf8_unicode_520_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `user_id` varchar(12) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '用户id',
  `username` varchar(12) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL COMMENT '用户名(昵称)',
  `password` varchar(100) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NOT NULL DEFAULT '123456' COMMENT '密码',
  `avatar` mediumtext CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '头像url，最大16MB',
  `email` varchar(20) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL DEFAULT NULL COMMENT '邮箱',
  `description` varchar(30) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL DEFAULT NULL COMMENT '用户描述',
  `background` mediumtext CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL COMMENT '用户主页背景图',
  `type` int(8) NOT NULL DEFAULT 0 COMMENT '用户类型：0学生；1老师',
  `semester` varchar(255) CHARACTER SET utf8 COLLATE utf8_unicode_520_ci NULL DEFAULT '202301' COMMENT '学期',
  PRIMARY KEY (`user_id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8 COLLATE = utf8_unicode_520_ci ROW_FORMAT = Dynamic;

SET FOREIGN_KEY_CHECKS = 1;
