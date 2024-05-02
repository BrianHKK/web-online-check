package com.hyy.webcheck.bean;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("paper_answer")
public class PaperAnswer {
    @TableId(type = IdType.AUTO)
    private Integer id; // id

    @Alias("选择题答案")
    private String answer;
    @Alias("描述")
    private String description;
    @Alias("学期")
    private String semester;
    @Alias("试卷图片")
    private String paperImg;
    @Alias("是否包含判断题")
    private Boolean judge;
    @Alias("选择题总数")
    private Integer questionTotal;
    @Alias("选择题分值")
    private Integer selectPoint;
    @Alias("判断题分值")
    private Integer judgePoint;
    @Alias("选择题总数")
    private Integer judgeTotal;
}
