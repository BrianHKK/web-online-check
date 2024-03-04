package com.hyy.webcheck.controller;

import cn.hutool.core.collection.CollectionUtil;
import cn.hutool.core.util.StrUtil;
import cn.hutool.poi.excel.ExcelReader;
import cn.hutool.poi.excel.ExcelUtil;
import cn.hutool.poi.excel.ExcelWriter;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Quiz;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.QuizService;
import io.swagger.annotations.Api;
import io.swagger.models.auth.In;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import javax.servlet.ServletOutputStream;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

@CrossOrigin
@RestController
@RequestMapping("/quiz")
@Api(value = "测验题目管理", tags = {"问题相关接口"})
public class QuizController {

    @Autowired
    QuizService quizService;

    @PostMapping("/add")
    public Result<Quiz> add(@RequestBody Quiz quiz){
        try {
            quizService.save(quiz);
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
    public Result<Quiz> update(@RequestBody Quiz quiz) {
        quizService.updateById(quiz);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<Quiz> delete(@PathVariable Integer id) {
        quizService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }

    
    @DeleteMapping("/delete/batch")
    public Result<Quiz> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        quizService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }
    
    @GetMapping("/selectAll")
    public Result<List<Quiz>> selectAll() {
        List<Quiz> quizList = quizService.list(new QueryWrapper<Quiz>().orderByDesc("id"));  // select * from quiz order by id desc
        return new Result<>(200, "操作成功", quizList);
    }
    
    @GetMapping("/selectById/{id}")
    public Result<Quiz> selectById(@PathVariable Integer id) {
        Quiz quiz = quizService.getById(id);
        return new Result<>(200, "操作成功", quiz);
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<Quiz>> selectByPage(@RequestParam Integer pageNum,
                               @RequestParam Integer pageSize,
                               @RequestParam String topic,
                               @RequestParam List<String> type) {
        QueryWrapper<Quiz> queryWrapper = new QueryWrapper<Quiz>().orderByDesc("id");
        queryWrapper.like(StrUtil.isNotBlank(topic), "topic", topic);
        queryWrapper.in(CollectionUtil.isNotEmpty(type), "type", type);
        // select * from quiz where topic like '%#{topic}%' and type like '%#{type}%'
        // select * from quiz where topic like '%#{topic}%' and type in (#{type}) (new)
        Page<Quiz> page = quizService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }

    @GetMapping("/export")
    public void exportData(@RequestParam(required = false) String topic,
                           @RequestParam(required = false) List<String> type,
                           @RequestParam(required = false) String ids,  //   1,2,3,4,5
                           HttpServletResponse response) throws IOException {
        ExcelWriter writer = ExcelUtil.getWriter(true);

        List<Quiz> list;
        QueryWrapper<Quiz> queryWrapper = new QueryWrapper<>();
        if (StrUtil.isNotBlank(ids)) {     // ["1", "2", "3"]   => [1,2,3]
            List<Integer> idsArr1 = Arrays.stream(ids.split(",")).map(Integer::valueOf).collect(Collectors.toList());
            queryWrapper.in("id", idsArr1);
        } else {
            // 第一种全部导出或者条件导出
            queryWrapper.like(StrUtil.isNotBlank(topic), "topic", topic);
            queryWrapper.in(CollectionUtil.isNotEmpty(type), "type", type);
        }
        list = quizService.list(queryWrapper);   // 查询出当前Quiz表的所有数据
        writer.write(list, true);

        response.setContentType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;charset=utf-8");
        response.setHeader("Content-Disposition", "attachment;filename=" + URLEncoder.encode("题目信息表", "UTF-8") + ".xlsx");
        ServletOutputStream outputStream = response.getOutputStream();
        writer.flush(outputStream, true);
        writer.close();
        outputStream.flush();
        outputStream.close();
    }

    @PostMapping("/import")
    public Result importData(MultipartFile file) throws IOException {
        ExcelReader reader = ExcelUtil.getReader(file.getInputStream());
        List<Quiz> quizList = reader.readAll(Quiz.class);
        // 写入数据到数据库
        try {
            quizService.saveBatch(quizList);
        } catch (Exception e) {
            e.printStackTrace();
            return new Result<>(500, "数据批量导入错误", null);
        }
        return new Result<>(200, "操作成功", null);
    }
}

