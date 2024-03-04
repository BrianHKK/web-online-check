package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Function;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.FunctionService;
import io.swagger.annotations.Api;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@CrossOrigin
@RestController
@RequestMapping("/function")
@Api(value = "功能管理", tags = {"功能相关接口"})
public class FunctionController {

    @Autowired
    FunctionService functionService;

    @PostMapping("/add")
    public Result<Function> add(@RequestBody Function function){
        try {
            functionService.save(function);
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
    public Result<Function> update(@RequestBody Function function) {
        functionService.updateById(function);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<Function> delete(@PathVariable Integer id) {
        functionService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<Function> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        functionService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<Function>> selectAll() {
        List<Function> functionList = functionService.list(new QueryWrapper<Function>());  // select * from function order by id desc
        return new Result<>(200, "操作成功", functionList);
    }

    @GetMapping("/selectById/{id}")
    public Result<Function> selectById(@PathVariable Integer id) {
        Function function = functionService.getById(id);
        return new Result<>(200, "操作成功", function);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<Function>> selectByPage(@RequestParam Integer pageNum,
                               @RequestParam Integer pageSize,
                               @RequestParam String name) {
        QueryWrapper<Function> queryWrapper = new QueryWrapper<Function>().orderByDesc("id");
        queryWrapper.like(StrUtil.isNotBlank(name), "name", name);
        // select * from function where topic like '%#{name}%'
        Page<Function> page = functionService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }
}

