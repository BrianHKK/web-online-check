package com.hyy.webcheck.controller;

import cn.hutool.core.util.StrUtil;
import cn.hutool.poi.excel.ExcelUtil;
import cn.hutool.poi.excel.ExcelWriter;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.Paper;
import com.hyy.webcheck.bean.PaperAnswer;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.PaperAnswerService;
import com.hyy.webcheck.service.impl.PaperService;
import io.swagger.annotations.Api;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;

import javax.servlet.ServletOutputStream;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;
import java.util.ArrayList;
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

    @Autowired
    PaperAnswerService paperAnswerService;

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
    public Result<Object> exportData(@RequestParam(required = false) String user_id,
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
        writer.setColumnWidth(0, 16);
        writer.setColumnWidth(1, 19);
        writer.setColumnWidth(8, 34);
        writer.setColumnWidth(9, 34);
        writer.setColumnWidth(10, 34);
        writer.setColumnWidth(12, 34);
        list = paperService.list(queryWrapper);   // 查询出当前User表的所有数据
        writer.write(list, true);

        // 只在semester或description不为空时才统计汇总信息
        if(StrUtil.isNotBlank(semester) || StrUtil.isNotBlank(description)) {
            try {
                QueryWrapper<PaperAnswer> queryWrapper2 = new QueryWrapper<>();
                queryWrapper2.like(StrUtil.isNotBlank(semester), "semester", semester);
                queryWrapper2.like(StrUtil.isNotBlank(description), "description", description);
                PaperAnswer paperAnswer = paperAnswerService.getOne(queryWrapper2);   // 查询出当前User表的所有数据
                int questionTotal = paperAnswer.getQuestionTotal();
                int[] correctCounts = new int[questionTotal];

                // 遍历 Paper 列表
                for (Paper paper : list) {
                    // 提取 correct 字段中的题号列表
                    String[] correctNumbers = paper.getCorrect().split(",");    // "0: 1. 1: 2"
                    for (String correctNumber : correctNumbers) {
                        // 将字符串转换为整数，并减去 1，因为数组索引从 0 开始
                        int number = Integer.parseInt(correctNumber) - 1;
                        // 如果该题号在 correct 中，则增加该题的正确数
                        if (paper.getCorrect().contains(correctNumber)) {
                            correctCounts[number]++;
                        }
                    }
                }
                // 计算小题得分总和
                int totalScore = 0;
                for (Paper paper : list) {
                    totalScore += paper.getScore();
                }
                // 计算平均分
                double averageScore = (double) totalScore / list.size();

                writer.setSheet("汇总信息"); // 指定工作表索引
                writer.setColumnWidth(0, 16);
                writer.setColumnWidth(1, 19);
                // 添加统计行到页脚
                List<List<String>> summary = new ArrayList<>();
                summary.add(Arrays.asList("试卷汇总信息"));
                summary.add(Arrays.asList("统计人数：" + list.size(), "平均分：" + String.format("%.2f", averageScore)));
                // 将数据写入 Excel
                writer.write(summary);

                // 计算每个小题的正确率，并添加到 Excel 的页脚中
                List<List<String>> footer = new ArrayList<>();
                for (int i = 0; i < questionTotal; i++) {
                    double accuracy = (double) correctCounts[i] * 100 / list.size();
                    footer.add(Arrays.asList("题目" + (i + 1) + "正确率：", String.format("%.2f", accuracy) + "%"));
                }
                writer.write(footer);
            } catch (Exception e) {
                return new Result<>(500, "汇总统计时发生错误，请检查所选的试卷是否为同一种", null);
            }
        }
        response.setContentType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;charset=utf-8");
        response.setHeader("Content-Disposition", "attachment;filename=" + URLEncoder.encode("成绩信息表", "UTF-8") + ".xlsx");
        ServletOutputStream outputStream = response.getOutputStream();
        writer.flush(outputStream, true);
        writer.close();
        outputStream.flush();
        outputStream.close();
        return null;
    }
}

