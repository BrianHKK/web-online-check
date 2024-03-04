package com.hyy.webcheck.bean;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("function")
public class Function {
    @TableId(type = IdType.AUTO)
    private Integer id; // id

    private String name; // 功能名字
    private String description; // 概述
    private Boolean enable; // 是否启用
}
