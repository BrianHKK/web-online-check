package com.hyy.webcheck;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableAsync;
import org.springframework.web.servlet.config.annotation.EnableWebMvc;

@SpringBootApplication
@MapperScan("com.hyy.webcheck.service")
@EnableWebMvc
@EnableAsync
public class WebCheckApplication {

    public static void main(String[] args) {
        SpringApplication.run(WebCheckApplication.class, args);
    }

}
