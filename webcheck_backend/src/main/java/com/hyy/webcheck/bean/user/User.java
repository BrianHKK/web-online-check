package com.hyy.webcheck.bean.user;

import cn.hutool.core.annotation.Alias;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;
import lombok.Data;

@Data
@TableName("users")
public class User {
    @TableId(type = IdType.AUTO)
    @Alias("序号")
    private Integer id;
    @Alias("用户id")
    private String userId;
    @Alias("用户名")
    private String username;
    @Alias("密码")
    private String password;
    @Alias("邮箱")
    private String email;
    @Alias("头像url")
    private String avatar;
    @Alias("用户描述")
    private String description;
    @Alias("用户主页背景图")
    private String background;
    @Alias("学期")
    private String semester;
    @Alias("用户类型")
    private Integer type;//用户类型
}
