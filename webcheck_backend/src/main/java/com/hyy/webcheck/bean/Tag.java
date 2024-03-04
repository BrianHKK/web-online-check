package com.hyy.webcheck.bean;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("tag")
public class Tag {
    @TableId(type = IdType.AUTO)
    private Integer id; // 标签id

    @Alias("标签名字")
    private String name; // 标签名字
    @Alias("概述")
    private String description; // 概述
    @Alias("颜色")
    private String color; // 颜色
}
