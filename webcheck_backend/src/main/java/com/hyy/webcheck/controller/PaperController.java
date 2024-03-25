package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import cn.hutool.poi.excel.ExcelUtil;
import cn.hutool.poi.excel.ExcelWriter;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Paper;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.PaperService;
import io.swagger.annotations.Api;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;

import javax.servlet.ServletOutputStream;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

@CrossOrigin
@RestController
@RequestMapping("/paper")
@Api(value = "题目标签管理", tags = {"题目标签相关接口"})
public class PaperController {

    @Autowired
    PaperService paperService;

    @PostMapping("/add")
    public Result<Paper> add(@RequestBody Paper paper){
        try {
            paperService.save(paper);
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
    public Result<Paper> update(@RequestBody Paper paper) {
        paperService.updateById(paper);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<Paper> delete(@PathVariable Integer id) {
        paperService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<Paper> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        paperService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<Paper>> selectAll() {
        List<Paper> paperList = paperService.list(new QueryWrapper<Paper>());  // select * from paper order by id desc
        return new Result<>(200, "操作成功", paperList);
    }

    @GetMapping("/selectById/{id}")
    public Result<Paper> selectById(@PathVariable Integer id) {
        Paper paper = paperService.getById(id);
        return new Result<>(200, "操作成功", paper);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<Paper>> selectByPage(@RequestParam Integer pageNum,
                                           @RequestParam Integer pageSize,
                                           @RequestParam String user_id,
                                           @RequestParam String username,
                                           @RequestParam String semester,
                                           @RequestParam String description) {
        QueryWrapper<Paper> queryWrapper = new QueryWrapper<Paper>().orderByDesc("id");
        queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
        queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
        queryWrapper.like(StrUtil.isNotBlank(semester), "semester", semester);
        queryWrapper.like(StrUtil.isNotBlank(description), "description", description);

        Page<Paper> page = paperService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }

    @GetMapping("/export")
    public void exportData(@RequestParam(required = false) String user_id,
                           @RequestParam(required = false) String username,
                           @RequestParam(required = false) String semester,
                           @RequestParam(required = false) String description,
                           @RequestParam(required = false) String ids,  //   1,2,3,4,5
                           HttpServletResponse response) throws IOException {
        ExcelWriter writer = ExcelUtil.getWriter(true);

        List<Paper> list;
        QueryWrapper<Paper> queryWrapper = new QueryWrapper<>();
        if (StrUtil.isNotBlank(ids)) {     // ["1", "2", "3"]   => [1,2,3]
            List<Integer> idsArr1 = Arrays.stream(ids.split(",")).map(Integer::valueOf).collect(Collectors.toList());
            queryWrapper.in("id", idsArr1);
        } else {
            // 第一种全部导出或者条件导出
            queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
            queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
            queryWrapper.like(StrUtil.isNotBlank(semester), "semester", semester);
            queryWrapper.like(StrUtil.isNotBlank(description), "description", description);
        }
        list = paperService.list(queryWrapper);   // 查询出当前User表的所有数据
        writer.write(list, true);

        response.setContentType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;charset=utf-8");
        response.setHeader("Content-Disposition", "attachment;filename=" + URLEncoder.encode("成绩信息表", "UTF-8") + ".xlsx");
        ServletOutputStream outputStream = response.getOutputStream();
        writer.flush(outputStream, true);
        writer.close();
        outputStream.flush();
        outputStream.close();
    }
}

