package com.hyy.webcheck.service.impl;

import com.alibaba.fastjson.JSONArray;
import com.alibaba.fastjson.JSONObject;
import com.hyy.webcheck.bean.*;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.ImgDao;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.Date;
import java.util.List;
import java.util.concurrent.TimeUnit;

@Service
public class ImgService {

    @Resource
    ImgDao imgDao;

    @Autowired
    RedisTemplate<String,String> redisTemplate;

    String PIC_ANSWER_PREFIX = "pic_answer_";


    public Result<List<Img>> searchImgList(Integer canshow){
        List<Img> res ;
        String key = "imgList";
        if(canshow != null){
            key = key + canshow.toString();
        }
        String str = redisTemplate.opsForValue().get(key);
        if(str == null){
            // 从数据库拿，放Redis里面
            res = imgDao.searchImg(canshow);
            str = JSONArray.toJSONString(res);
            redisTemplate.opsForValue().set(key, str);
            redisTemplate.expire(key,1, TimeUnit.HOURS);
            System.out.println("Save ImgList into Redis:" + str + " --- time:" + new Date().toString());
        }else {
            //从Redis拿
            res = JSONArray.parseArray(str,Img.class);
        }
        if(res == null){
            return new Result<>(500,"图片不存在",null);
        }else{
            return new Result<>(200,"查询成功",res);
        }
    }


    public Result<Boolean> addImg(Integer questionId, String url) {
        String message = "";
        int status = 0;
        Boolean res = false;
        try{
            res = imgDao.addImg(questionId,url) > 0 ? true : false;
            //删除Redis缓存
            redisTemplate.delete("imgList*");
            if(res){
                message = "图片增加成功";
                status = 200;
            }else{
                status = 500;
                message = "图片增加失败";
            }
        }catch(Exception e){
            message = e.getMessage();
            res = false;
            status = 500;
        }finally {
            return new Result<>(status,message,res);
        }
    }

    public Result<Boolean> updateImg(Integer questionId, String url,Integer imgId) {
        String message = "";
        int status = 0;
        Boolean res = false;
        try{
            res = imgDao.updateImg(questionId,url,imgId) > 0 ? true : false;
            redisTemplate.delete("imgList*");
            if(res){
                message = "图片修改成功";
                status = 200;
            }else{
                message = "图片修改失败";
                status = 500;
            }
        }catch(Exception e){
            message = e.getMessage();
            res = false;
            status = 500;
        }finally {
            return new Result<>(status,message,res);
        }
    }

    public Result<Boolean> deleteImg(Integer imgId){
        if(imgId == null){
            return  new Result<>(500,"图片id为空",false);
        }
        if(imgDao.deleteImg(imgId)>0){
            redisTemplate.delete("imgList*");
            return new Result<>(200,"删除成功",true);
        }else{
            return new Result<>(500,"删除失败",false);
        }
    }

    public Result<Boolean> postAnswerImg(Integer answerId, String baseStr,Float similarity) {
        AnswerImg answerImg = new AnswerImg();
        answerImg.setAnswerId(answerId);
        answerImg.setBase64(baseStr);
        answerImg.setSimilarity(similarity);
        answerImg.setDate(new Date());
        redisTemplate.opsForValue().set(PIC_ANSWER_PREFIX+answerId,JSONObject.toJSONString(answerImg));
        redisTemplate.expire(PIC_ANSWER_PREFIX+answerId,90,TimeUnit.DAYS);
        return new Result<>(200,"缓存成功",true);
    }


    public Result<AnswerImg> getAnswerImg(Integer answerId) {
        AnswerImg answerImg = JSONObject.parseObject(redisTemplate.opsForValue().get(PIC_ANSWER_PREFIX+answerId),AnswerImg.class);
        return new Result<>(200,"获取缓存成功",answerImg);
    }
}
