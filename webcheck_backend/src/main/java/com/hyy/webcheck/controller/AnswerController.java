package com.hyy.webcheck.controller;

import com.hyy.webcheck.bean.Answer;
import com.hyy.webcheck.bean.StudentHtml;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.AnswerService;
import com.hyy.webcheck.service.impl.ErrService;
import com.hyy.webcheck.service.impl.UserService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiImplicitParam;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.io.IOException;
import java.util.List;

@RestController
@RequestMapping("/answer")
@CrossOrigin
@Api(value = "答案管理", tags = {"答案管理接口"})
public class AnswerController {

    @Autowired
    AnswerService answerService;

    @Autowired
    UserService userService;

    @Autowired
    ErrService errService;

    //
    @ApiOperation(value = "获取单个问题的回答列表", notes = "根据问题id获取对应的所有学生回答")
    @GetMapping("/get")
    public List<Answer> getAnswers(Integer questionId) {
        List<Answer> list = answerService.getAnswers(questionId);
        return list;
    }

    //根据问题id获取对应的所有学生回答
    @ApiOperation(value = "模糊匹配所有学生回答", notes = "根据问题、学号、姓名查找对应的回答")
    @GetMapping("/multi-get")
    public List<Answer> getAnswersByIds(@RequestParam(value = "questionIds") Integer [] questionIds,
                           @RequestParam(value = "userId",defaultValue = "") String userId,
                           @RequestParam(value = "username",defaultValue = "") String username) {
        List<Answer> list = answerService.getAnswersByIds(questionIds,userId,username);
        for(int i=0;i< list.size();i++){
            Answer answer = list.get(i);
            list.get(i).setErrInfo(errService.getErrResultFromQUid(answer.getUserId(),answer.getQuestionId(),true));
        }
        return list;
    }


    @ApiOperation(value = "回答评分", notes = "修改单个回答的评分")
    @PostMapping("/score")
    public String judgeScore(Integer answerId, Integer score,String userId) {
            //  TODO: 对接口做一个token校验
            //  if(userService.checkUser(userId)>0){
            System.out.println("/answer/score:"+ userId +" judge " + answerId + " score: "+score);

            if (answerService.judgeScore(answerId, score)) {
                return "OK";
            }else{
                return "FAIL";
            }
//        } else {
//            return "FAIL";
//        }
    }

    @ApiOperation(value = "默认评满分（无用）", notes = "修改单个回答的评分为100")
    @PostMapping("/score/default")
    public String judgeScore(Integer answerId,String userId) {
//        TODO: 对接口做一个token校验，后续需要废止
//        if(userService.checkUser(userId,username)>0){
            System.out.println("/answer/score/default:"+ userId +" judge " + answerId + " score:100 ");
            if (answerService.judgeScore(answerId, 100)) {
                return "OK";
            }else{
                return "FAIL";
            }
//        } else {
//            return "FAIL";
//        }
    }

    @ApiOperation(value = "给所有评测通过的自动评100", notes = "好像是之前临时写的，现在应该没用了")
    @GetMapping("/result/judgeAllSuccess")
    public String judgeAllSuccess(){
        return answerService.judgeAllSuccess();
    }


    @ApiOperation(value = "上传答案", notes = "根据学号、问题、内容、截图宽度（可选）上传新答案")
    @PostMapping("/post")
    public String postAnswer(    @RequestParam String userId,
                                 @RequestParam Integer questionId,
                                 @RequestParam String content,
                                 @RequestParam(required = false) Integer screenWidth  ) {
        if (answerService.postAnswer(userId, questionId, content, screenWidth).getData()) {
            return "OK";
        } else {
            return "FAIL";
        }
    }

    @ApiOperation(value = "图片比较（旧）", notes = "比较两个base64转码的图片相似度")
    @PostMapping("/compare")
    public Result<Float> CompareAnswer(String pic1,String pic2) {

        float percent = answerService.compare(answerService.getData(pic1), answerService.getData(pic2));

        if (percent == 0) {
            return new Result<>(500,"无法比较",0.0f);
//            return "无法比较";
        } else {
            return new Result<>(200,"两张图片相似度为："+percent+"%",percent);
//            return "两张图片的相似度为：" + percent + "%";
        }
    }

    @ApiOperation(value = "图片比较（新）", notes = "比较两个base64转码的图片相似度")
    @PostMapping("/newcompare")
    public Result<Float> newCompareAnswer(String pic1,String pic2) throws IOException {
        return answerService.pyCompare(pic1,pic2);
    }

//    @GetMapping("/search")
//    public Result<String> searchAnswer(Integer answerId){
//        return answerService.searchAnswer(answerId);
//    }

    @ApiOperation(value = "获取html内容", notes = "根据回答id返回学生答案")
    @GetMapping("/search")
    public Result<StudentHtml> searchAnswer(Integer answerId){
        return answerService.searchStudentHtml(answerId);
    }

}

