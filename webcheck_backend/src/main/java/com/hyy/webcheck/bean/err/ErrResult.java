package com.hyy.webcheck.bean.err;

import lombok.Data;

import java.util.Date;

@Data
//关于某一个学生的问题检测结果
public class ErrResult {
    Integer questionId;
    String questionTitle;
    String content;
    Date updateTime;
    Date showTime;
}
