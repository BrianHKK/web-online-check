package com.hyy.webcheck.controller;

import com.hyy.webcheck.bean.Question;
import com.hyy.webcheck.bean.QuestionWithScore;
import com.hyy.webcheck.bean.SimpleQuestion;
import com.hyy.webcheck.bean.user.UserToken;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.QuestionService;
import com.hyy.webcheck.service.impl.UserService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.Date;
import java.util.List;

@RestController
@RequestMapping("/question")
@CrossOrigin
@Api(value = "问题管理", tags = {"问题相关接口"})
public class QuestionController {
    @Autowired
    QuestionService questionService;

    @Autowired
    UserService userService;

    @ApiOperation(value = "获取所有问题")
    @GetMapping("/get")
    public List<Question> getQuestion() {
        List<Question> list = questionService.getQuestion();
        return list;
    }

    @ApiOperation(value = "简易地获取所有问题" ,notes = "仅获取标题和id")
    @GetMapping("/list/score")
    public List<QuestionWithScore> getQuestionInfoWithScore() {
        List<QuestionWithScore> list = questionService.getQuestionInfoWithScore();
        return list;
    }

    @ApiOperation(value = "获取展示的问题列表")
    @GetMapping("/getlist")
    public List<SimpleQuestion> getQuestionInfo(@RequestParam(value = "show", required = false) Integer show) {
        List<SimpleQuestion> list = questionService.getQuestionInfo(show);
        return list;
    }

    @ApiOperation(value = "获取单个问题的参考html")
    @GetMapping("/search")
    public Result<String> searchQuestion(Integer questionId){
        return questionService.searchQuestion(questionId);
    }


    @ApiOperation(value = "根据问题id获取对应的所有学生回答")
    @GetMapping("/all-score")
    public Result<List<QuestionWithScore>> getAllQuestionScore() {
        return questionService.getAllQuestionScore();
    }


    @ApiOperation(value = "上传实验题目")
    @PostMapping("/post")
    public Result<Boolean> postQuestion(String title, String content, String userId,
                                        String password, String html, Integer display,Integer show,
                                        String description, String example, Date ddl) {
        if(display == null)display = 0;
        if(show == null) show = 1;
        return questionService.postQuestion(title,content,userId,password,html,display,show,description,example,ddl);
    }

//    @PostMapping("/new-post")
//    public Result<Boolean> postQuestion1(@RequestBody Question question ) {
//        if(question.getDisplay() == null){
//            question.setDisplay(0);
//        }
//        return questionService.postQuestion(question);
//    }


    //    TODO：每次迭代就加参数，受不了了。改换一个JSON对象直接传进来解构。
    @ApiOperation(value = "更新实验题目")
    @PostMapping("/update")
    public Result<Boolean> updateQuestion(Integer questionId, String title, String content,
                                          String userId,String password,String html,
                                          Integer display,Integer show,String description,String example,Date ddl) {
        if(display == null) display = 0;
        if(show == null) show = 1;
        if(description == null || description == "null") description = "";
        if(example == null || example == "null") example = "";
        return questionService.updateQuestion(questionId,title,content,userId,password,html,
                display,show,description,example,ddl);
    }

    @ApiOperation(value = "删除实验题目")
    @PostMapping("/delete")
    public Result<Boolean> deleteQuestion(Integer questionId,String userId,String password) {
        UserToken userToken = userService.checkUserToken(userId,password);
        if(userToken==null || userToken.getType() == 0){
            return new Result<>(500,"用户异常 或 权限不足",false);
        }else{
            return questionService.deleteQuestion(questionId);
        }
    }
}

