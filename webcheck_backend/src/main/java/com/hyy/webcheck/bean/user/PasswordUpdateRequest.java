package com.hyy.webcheck.bean.user;

import lombok.Data;

@Data
public class PasswordUpdateRequest {
    private String userId;
    private String oldPassword;
    private String newPassword;
}
