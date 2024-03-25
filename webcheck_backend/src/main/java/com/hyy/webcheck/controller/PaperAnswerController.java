package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.PaperAnswer;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.PaperAnswerService;
import io.swagger.annotations.Api;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@CrossOrigin
@RestController
@RequestMapping("/paperAnswer")
@Api(value = "功能管理", tags = {"功能相关接口"})
public class PaperAnswerController {

    @Autowired
    PaperAnswerService paperAnswerService;

    @PostMapping("/add")
    public Result<PaperAnswer> add(@RequestBody PaperAnswer paperAnswer){
        try {
            paperAnswerService.save(paperAnswer);
        } catch (Exception e) {
            if(e instanceof DuplicateKeyException) {
                return new Result<>(500, "插入数据库错误", null);
            } else {
                return new Result<>(500, "系统错误", null);
            }
        }
        return new Result<>(200, "操作成功", null);
    }

    @PutMapping("/update")
    public Result<PaperAnswer> update(@RequestBody PaperAnswer paperAnswer) {
        paperAnswerService.updateById(paperAnswer);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<PaperAnswer> delete(@PathVariable Integer id) {
        paperAnswerService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<PaperAnswer> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        paperAnswerService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<PaperAnswer>> selectAll() {
        List<PaperAnswer> paperAnswerList = paperAnswerService.list(new QueryWrapper<PaperAnswer>());  // select * from paperAnswer order by id desc
        return new Result<>(200, "操作成功", paperAnswerList);
    }

    @GetMapping("/selectById/{id}")
    public Result<PaperAnswer> selectById(@PathVariable Integer id) {
        PaperAnswer paperAnswer = paperAnswerService.getById(id);
        return new Result<>(200, "操作成功", paperAnswer);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<PaperAnswer>> selectByPage(@RequestParam Integer pageNum,
                               @RequestParam Integer pageSize,
                               @RequestParam String semester) {
        QueryWrapper<PaperAnswer> queryWrapper = new QueryWrapper<PaperAnswer>();
        queryWrapper.like(StrUtil.isNotBlank(semester), "semester", semester);
        // select * from paperAnswer where topic like '%#{semester}%'
        Page<PaperAnswer> page = paperAnswerService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }
}

