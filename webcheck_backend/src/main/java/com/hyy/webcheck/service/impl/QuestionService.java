package com.hyy.webcheck.service.impl;

import com.alibaba.fastjson.JSONArray;
import com.hyy.webcheck.bean.*;
import com.hyy.webcheck.bean.user.UserToken;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.QuestionDao;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Set;
import java.util.concurrent.TimeUnit;

@Service
public class QuestionService {

    @Resource
    QuestionDao questionDao;

    @Autowired
    UserService userService;

    @Autowired
    RedisTemplate<String,String> redisTemplate;

    String questionListKey = "question/list";
    String questionInfoKey = "question/info";

    public List<Question> getQuestion() {
        List<Question> list;
        String str = redisTemplate.opsForValue().get(questionListKey);
        if(str == null){
            // 从数据库拿，放Redis里面
            list = questionDao.getQuestions();
            str = JSONArray.toJSONString(list);
            redisTemplate.opsForValue().set(questionListKey, str);
            redisTemplate.expire(questionListKey,10,TimeUnit.MINUTES);
            System.out.println("Save "+ questionListKey+ " into Redis. time: " + new Date().toString());
        } else {
            //从Redis拿
            list = JSONArray.parseArray(str,Question.class);
        }
        return list;
    }

    public List<SimpleQuestion> getQuestionInfo(Integer show) {
        List<SimpleQuestion> list ;
        show = show == null ?  -1  : show;
        String key = questionInfoKey  + show.toString();
        String str = redisTemplate.opsForValue().get(key);
        if(str == null){
            show = show == -1 ? null : show;
            // 从数据库拿，放Redis里面
            list = questionDao.getQuestionInfo(show);
            str = JSONArray.toJSONString(list);
            redisTemplate.opsForValue().set(key, str);
            redisTemplate.expire(key,1,TimeUnit.HOURS);
            System.out.println("Save " + key +" into Redis: --- time:" + new Date().toString());
        }else {
            //从Redis拿
            list = JSONArray.parseArray(str,SimpleQuestion.class);
        }
        return list;
    }


    public List<QuestionWithScore> getQuestionInfoWithScore() {
        List<QuestionWithScore> list ;
        String key = questionInfoKey + "all_score";
        String str = redisTemplate.opsForValue().get(key);
        if(str == null){
            // 从数据库拿，放Redis里面
            list = questionDao.getQuestionInfoWithScore();
            str = JSONArray.toJSONString(list);
            redisTemplate.opsForValue().set(key, str);
            redisTemplate.expire(key,1,TimeUnit.HOURS);
            System.out.println("Save " + key + " into Redis: --- time:" + new Date().toString());
        }else {
            //从Redis拿
            list = JSONArray.parseArray(str,QuestionWithScore.class);
        }
        return list;
    }

    public Result<String> searchQuestion(Integer questionId){
        String ans = questionDao.searchQuestion(questionId);
        if(ans == null){
            return new Result<>(500,"问题不存在",ans);
        }else{
            return new Result<>(200,"查询成功",ans);
        }
    }

    public Result<Boolean> postQuestion(String title, String content,
                                        String userId,String password,
                                        String html,Integer display,Integer show,
                                        String description,String example,Date ddl) {
        UserToken userToken =  userService.checkUserToken(userId,password);
        if(userToken == null){
            return new Result<>(500,"账号不存在",false);
        }else if(userToken.getType() == 0){
            return new Result<>(500,"权限不足",false);
        }else{
            Date date = new Date();
            SimpleDateFormat df = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");//设置日期格式
            String dateTime = df.format(date); // Formats a Date into a date/time string.
            System.out.println("提交问题：用户ID："+userId + " -- 问题标题："+ title + "-- 时间："+dateTime);
            String ddlTime = df.format(ddl);
            //删除Redis缓存
            deleteQuestionInRedis();

            if (questionDao.postQuestion(title, content,userId,  dateTime,html,display,show,description,example,ddlTime) == 1) {
                return new Result<>(200,"问题提交成功",true);
            }
            return new Result<>(500,"问题提交失败",false);
        }
    }

    public Result<List<QuestionWithScore>> getAllQuestionScore(){
        List<QuestionWithScore> list = new ArrayList<>();
        List<Question> questions = getQuestion();
        for(int i=0;i<questions.size();i++){
            Integer id = questions.get(i).getQuestionId();
            QuestionWithScore questionWithScore = new QuestionWithScore();
            questionWithScore.setQuestionId(id);
            questionWithScore.setTitle(questions.get(i).getTitle());
            questionWithScore.setUserScores(
                questionDao.getUserScoreList(id)
            );
            list.add(questionWithScore);
        }
        return new Result<>(200, "获取分数成功", list);
    }

    public Result<Boolean> updateQuestion(Integer questionId, String title,String content,
                                          String userId,String password,String html,Integer display,Integer show,
                                          String description,String example,Date ddl){
        UserToken userToken =  userService.checkUserToken(userId,password);
        if(userToken == null){
            return new Result<>(500,"账号不存在",false);
        }else if(userToken.getType() == 0){
            return new Result<>(500,"权限不足",false);
        }else{
            //删除Redis缓存
            deleteQuestionInRedis();

            Date date = new Date();
            SimpleDateFormat df = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");//设置日期格式
            String dateTime = df.format(date); // Formats a Date into a date/time string.
            String ddlTime = df.format(ddl);
            System.out.println("更新问题：用户ID："+userId + " -- 问题标题："+ title + "-- 时间："+dateTime);
            if(questionDao.updateQuestion(questionId,title,content,userId,dateTime,html,display,show,description,example,ddlTime)>0){
                return new Result<>(200,"更新成功",true);
            }else{
                return new Result<>(500,"更新失败",false);
            }
        }
    }


    public Result<Boolean> deleteQuestion(int questionId){
        if(questionDao.deleteQuestion(questionId)>0){
            //删除Redis缓存
            deleteQuestionInRedis();

            return new Result<>(200,"删除成功",true);
        }else{
            return new Result<>(500,"删除失败",false);
        }
    }

    public void deleteQuestionInRedis(){
        redisTemplate.delete(questionListKey);
        Set<String> keys = redisTemplate.keys(questionInfoKey + "*");
        redisTemplate.delete(keys);
    }

}
