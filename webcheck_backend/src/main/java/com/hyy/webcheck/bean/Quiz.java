package com.hyy.webcheck.bean;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("quiz")
public class Quiz {
    @TableId(type = IdType.AUTO)
    private Integer id; // 测验题目id

    @Alias("题目")
    private String topic; // 题目
    @Alias("类型")
    private String type; // 类型
    @Alias("答案")
    private String answer; // 答案
}
