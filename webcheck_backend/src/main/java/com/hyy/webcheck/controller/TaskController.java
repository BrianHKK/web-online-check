package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import cn.hutool.poi.excel.ExcelUtil;
import cn.hutool.poi.excel.ExcelWriter;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Task;
import com.hyy.webcheck.bean.user.User;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.TaskService;
import com.hyy.webcheck.service.impl.TaskService;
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
@RequestMapping("/task")
@Api(value = "题目标签管理", tags = {"题目标签相关接口"})
public class TaskController {

    @Autowired
    TaskService taskService;

    @PostMapping("/add")
    public Result<Task> add(@RequestBody Task task){
        try {
            QueryWrapper<Task> queryWrapper = new QueryWrapper<Task>();
            queryWrapper.eq(StrUtil.isNotBlank(task.getUserId()), "user_id", task.getUserId());
            List<Task> tasks = taskService.list(queryWrapper);
            task.setSubmitTime(tasks.size() + 1);
            taskService.save(task);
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
    public Result<Task> update(@RequestBody Task task) {
        taskService.updateById(task);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<Task> delete(@PathVariable Integer id) {
        taskService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<Task> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        taskService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<Task>> selectAll() {
        List<Task> taskList = taskService.list(new QueryWrapper<Task>());  // select * from task order by id desc
        return new Result<>(200, "操作成功", taskList);
    }

    @GetMapping("/selectById/{id}")
    public Result<Task> selectById(@PathVariable Integer id) {
        Task task = taskService.getById(id);
        return new Result<>(200, "操作成功", task);
    }

    @GetMapping("/selectByUserId/{user_id}")
    public Result<List<Task>> selectByUserId(@PathVariable String user_id) {
        QueryWrapper<Task> queryWrapper = new QueryWrapper<Task>();
        queryWrapper.eq(StrUtil.isNotBlank(user_id), "user_id", user_id);
        // select * from task where user_id = '#{user_id}'
        List<Task> task = taskService.list(queryWrapper);
        return new Result<>(200, "操作成功", task);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<Task>> selectByPage(@RequestParam Integer pageNum,
                               @RequestParam Integer pageSize,
                               @RequestParam String user_id,
                               @RequestParam String username) {
        QueryWrapper<Task> queryWrapper = new QueryWrapper<Task>().orderByDesc("id");
        queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
        queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
        // select * from task where topic like '%#{name}%'
        Page<Task> page = taskService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }

    @GetMapping("/export")
    public void exportData(@RequestParam(required = false) String user_id,
                           @RequestParam(required = false) String username,
                           @RequestParam(required = false) String ids,  //   1,2,3,4,5
                           HttpServletResponse response) throws IOException {
        ExcelWriter writer = ExcelUtil.getWriter(true);

        List<Task> list;
        QueryWrapper<Task> queryWrapper = new QueryWrapper<>();
        if (StrUtil.isNotBlank(ids)) {     // ["1", "2", "3"]   => [1,2,3]
            List<Integer> idsArr1 = Arrays.stream(ids.split(",")).map(Integer::valueOf).collect(Collectors.toList());
            queryWrapper.in("id", idsArr1);
        } else {
            // 第一种全部导出或者条件导出
            queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
            queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
        }
        list = taskService.list(queryWrapper);   // 查询出当前User表的所有数据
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

