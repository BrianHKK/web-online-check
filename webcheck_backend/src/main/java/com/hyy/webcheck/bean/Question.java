package com.hyy.webcheck.bean;

import lombok.Data;
import org.apache.ibatis.annotations.Param;

import java.util.Date;

@Data
public class Question {
    private Integer questionId;//问题id

    private String title;//实验标题

    private String content;//内容

    private String userId;//作者名字

    private String username;//作者名字

    private Date releaseTime;//文章创建时间

    private Date updateTime;//文章最后一次更新时间

//    private String img;//图片效果

    private String html;// 比对的html内容

    private Integer display;// 展示的方式 null、0默认图片，1为iframe

    private Integer show;// 是否开放给学生 0不开放，1为开放

    private String description;// 实验的说明性文字

    private String example;// 模板HTML

    private Date ddl; // 实验截止日期

    private Integer type; // 实验类型，0是html、1是js

}
