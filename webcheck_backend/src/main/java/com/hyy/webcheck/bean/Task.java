package com.hyy.webcheck.bean;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

import java.util.Date;

@Data
@TableName("task")
public class Task {
    @TableId(type = IdType.AUTO)
    private Integer id; // id

    @Alias("学生id")
    private String userId;
    @Alias("姓名")
    private String username;
    @Alias("内容")
    private String content;
    @Alias("提交时间")
    private String releaseTime;
    @Alias("分数")
    private Integer score;
    @Alias("评论")
    private String comment;
    @Alias("提交次数")
    private Integer submitTime;
}
