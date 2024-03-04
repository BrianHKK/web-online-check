package com.hyy.webcheck.controller;

import com.hyy.webcheck.bean.Code;
import com.hyy.webcheck.bean.Img;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.CodeService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.apache.ibatis.annotations.Param;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/code")
@CrossOrigin
@Api(value="代码管理",tags = {"校验代码管理接口"})
public class CodeController {

    @Autowired
    CodeService codeService;

    @ApiOperation(value = "获取问题的校验代码")
    @GetMapping("/get")
    public Result<List<Code>> searchCodeList(Integer questionId){
        return codeService.searchCode(questionId);
    }


    @ApiOperation(value = "获取指定回答的校验结果")
    @GetMapping("/result/get")
    public Result<String> getResult(Integer questionId,Integer answerId){
        return codeService.getResult(questionId,answerId);
    }

    @ApiOperation(value = "提交指定回答的校验结果")

    @PostMapping("/result/post")
    public Result<Boolean> postResult(Integer questionId,Integer answerId,String content){
        return codeService.postResult(questionId,answerId,content);
    }


    @ApiOperation(value = "提交指定问题的校验代码")
    @PostMapping("/add")
    public Result<Boolean> postCheckCode(Integer questionId,String code){
        return codeService.postCheckCode(questionId,code);
    }

    @ApiOperation(value = "更新指定问题的校验代码")
    @PostMapping("/update")
    public Result<Boolean> updateCheckCode(Integer codeId,Integer questionId,String code){
        return codeService.updateCheckCode(codeId,questionId,code);
    }

    @ApiOperation(value = "删除指定问题的校验代码")
    @PostMapping("/delete")
    public Result<Boolean> deleteCode(Integer codeId,Integer questionId){
        return codeService.deleteCode(codeId,questionId);
    }


}

