package com.hyy.webcheck.controller;

import com.hyy.webcheck.service.impl.CurrentSemester;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/semester")
@Api(value = "学期管理", tags = {"学期管理接口"})
public class SemesterController {

    @Autowired
    private CurrentSemester currentSemester;

    @ApiOperation(value = "获取当前的学期")
    @GetMapping("/")
    public String getCurrentSemester() {
        return currentSemester.getSemester();
    }

    @ApiOperation(value = "设置当前的学期")
    @PostMapping ("/")
    public void setCurrentSemester(@RequestBody String semester) {
        currentSemester.setSemester(semester);
    }
}
