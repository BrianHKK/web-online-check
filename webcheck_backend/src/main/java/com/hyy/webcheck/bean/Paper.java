package com.hyy.webcheck.bean;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("paper")
public class Paper {
    @TableId(type = IdType.AUTO)
    private Integer id; // id

    @Alias("学生id")
    private String userId;
    @Alias("姓名")
    private String username;
    @Alias("上传图片链接")
    private String picture;
    @Alias("识别结果链接")
    private String result;
    @Alias("结果数组链接")
    private String array;
    @Alias("分数")
    private Integer score;
    @Alias("总分")
    private Integer fullScore;
    @Alias("答案")
    private String answer;
    @Alias("正确题号")
    private String correct;
    @Alias("错误题号")
    private String wrong;
    @Alias("学期")
    private String semester;
    @Alias("概述")
    private String description;
}
