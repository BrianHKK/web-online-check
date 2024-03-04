package com.hyy.webcheck.bean.user;

import lombok.Data;

@Data
public class UserToken {
        private String userId;
        private String userName;
        private String semester;
        private Integer type; // 用户类型
        private String token; // 生产token
}
