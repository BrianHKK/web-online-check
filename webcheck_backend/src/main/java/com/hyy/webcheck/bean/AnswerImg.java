package com.hyy.webcheck.bean;

import lombok.Data;

import java.util.Date;

@Data
public class AnswerImg {
    Integer answerId;
    String base64;
    Float similarity;
    Date date;
}
