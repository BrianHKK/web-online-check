package com.hyy.webcheck.service.impl;

import lombok.Getter;
import org.springframework.stereotype.Component;

@Getter
@Component
public class CurrentSemester {
    private String semester = "202301"; // 默认值为当前学期

    public void setSemester(String semester) {
        this.semester = semester;
    }
}
