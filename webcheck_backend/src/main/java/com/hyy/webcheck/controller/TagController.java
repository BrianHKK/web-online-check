package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Tag;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.TagService;
import io.swagger.annotations.Api;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@CrossOrigin
@RestController
@RequestMapping("/tag")
@Api(value = "题目标签管理", tags = {"题目标签相关接口"})
public class TagController {

    @Autowired
    TagService tagService;

    @PostMapping("/add")
    public Result<Tag> add(@RequestBody Tag tag){
        try {
            tagService.save(tag);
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
    public Result<Tag> update(@RequestBody Tag tag) {
        tagService.updateById(tag);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<Tag> delete(@PathVariable Integer id) {
        tagService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<Tag> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        tagService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<Tag>> selectAll() {
        List<Tag> tagList = tagService.list(new QueryWrapper<Tag>());  // select * from tag order by id desc
        return new Result<>(200, "操作成功", tagList);
    }

    @GetMapping("/selectById/{id}")
    public Result<Tag> selectById(@PathVariable Integer id) {
        Tag tag = tagService.getById(id);
        return new Result<>(200, "操作成功", tag);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<Tag>> selectByPage(@RequestParam Integer pageNum,
                               @RequestParam Integer pageSize,
                               @RequestParam String name) {
        QueryWrapper<Tag> queryWrapper = new QueryWrapper<Tag>().orderByDesc("id");
        queryWrapper.like(StrUtil.isNotBlank(name), "name", name);
        // select * from tag where topic like '%#{name}%'
        Page<Tag> page = tagService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }
}

