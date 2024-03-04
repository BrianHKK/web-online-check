package com.hyy.webcheck.controller;

import com.hyy.webcheck.bean.err.ErrResult;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.ErrService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.apache.ibatis.annotations.Param;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/err")
@CrossOrigin
@Api(value="错误管理",tags = {"错误管理接口"})
public class ErrController {

    @Autowired
    ErrService errService;

    @ApiOperation(value="根据学号获取学生的错误列表（可废弃）")
    @GetMapping("/get")
    Result<List<ErrResult>> getErrResultFromUid(@Param("userId") String userId){
        return errService.getErrResultFromUid(userId);
    }
}



