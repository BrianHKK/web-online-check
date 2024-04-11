package com.hyy.webcheck.service.impl;

import com.alibaba.fastjson.JSON;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Answer;
import com.hyy.webcheck.bean.CSVData;
import com.hyy.webcheck.bean.err.ErrorMapping;
import com.hyy.webcheck.bean.err.SimpleErr;
import com.hyy.webcheck.bean.user.User;
import com.hyy.webcheck.bean.user.UserScore;
import com.hyy.webcheck.bean.user.UserToken;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.exception.ServiceException;
import com.hyy.webcheck.mapper.UserMapper;
import com.hyy.webcheck.service.AnswerDao;
import com.hyy.webcheck.service.ErrDao;
import com.hyy.webcheck.service.UserDao;
import org.jetbrains.annotations.NotNull;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.redis.core.RedisTemplate;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;
import java.util.concurrent.TimeUnit;

@Service
public class UserService extends ServiceImpl<UserMapper, User> {

    @Autowired
    UserDao userDao;

    @Autowired
    AnswerDao answerDao;

    @Autowired
    ErrDao errDao;

    @Autowired
    RedisTemplate<String,String> redisTemplate;

    @Autowired
    CurrentSemester currentSemester;

    @Resource
    UserMapper userMapper;

    public List<String> getAllUserId() {
        return userDao.getAllUserId();
    }

    public List<UserScore> getAllStudentScore(){
        List<User> users = userDao.getAllStudent(currentSemester.getSemester());
        List<UserScore> res = new ArrayList<UserScore>();
        for(int i=0;i<users.size();i++){
            UserScore userScore = new UserScore();
            userScore.setUserId(users.get(i).getUserId());
            userScore.setUserName(users.get(i).getUsername());
            userScore.setAnswerList(answerDao.getAllScoreByStudent(userScore.getUserId()));
            res.add(userScore);
        }
        return res;
    }

    // 获取全部学生的提交列表
    public CSVData getCSVData(){

        List<User> users = userDao.getAllStudent(currentSemester.getSemester());
        List<Answer> answers = answerDao.getAllQuestionAnswer();
        CSVData csvData = new CSVData();
        csvData.setUsers(users);
        csvData.setAnswers(answers);
        return csvData;
    }

    public UserScore getStudentScoreById(String userId,String username,Integer userType){
        UserScore userScore = new UserScore();
        userScore.setUserId(userId);
        userScore.setUserName(username);
        userScore.setAnswerList(answerDao.getAllScoreByStudent(userScore.getUserId()));
        List<Answer> answers = userScore.getAnswerList();

        for (Answer answer : answers) {
            Integer questionId = answer.getQuestionId();
            Integer submitTimes = answer.getSubmitTimes();
            SimpleErr errInfo = errDao.getErrResultFromQUid(userId, questionId);
            if (userType == 0 && errInfo != null && (!errInfo.getContent().equals("[]")) && submitTimes < 7) {
                System.out.println("简化学生错误类型，当前次数：" + submitTimes.toString());
                String contentArrStr = errInfo.getContent();
                String maskContent = simplyErrContent(contentArrStr);
                errInfo.setContent(maskContent);
                System.out.println(maskContent);

            }
            answer.setErrInfo(errInfo);
        }
        return userScore;
    }

    public User getUserInfoById(String userId) {

        return userDao.getUserInfoById(userId);
    }


    public boolean insertLoginInfo(String userId, String password) {
        return userDao.insertLoginInfo(userId, password) == 1;
    }


    public boolean insertRegisterInfo(String userId, String password) {
        return userDao.insertRegisterInfo(userId, password) == 1;
    }


    public boolean updateAvatarUrl(String userId, String avatar) {
        return userDao.updateAvatarUrl(userId, avatar) == 1;
    }


    public boolean updateBackground(String userId, String background) {
        return userDao.updateBackground(userId, background) == 1;
    }


    public boolean updateDescription(String userId, String description) {
        return userDao.updateDescription(userId, description) == 1;
    }


    public boolean updateEmail(String userId, String email) {
        return userDao.updateEmail(userId, email) == 1;
    }


    public boolean updateUsername(String userId, String username) {
        return userDao.updateUsername(userId, username) == 1;
    }


    public Result<Boolean> updatePassword(String userId, String oldPassword, String newPassword) {

        userDao.updatePassword(userId, oldPassword,newPassword);
//        int res =  userDao.updatePassword(userId, oldPassword,newPassword);
//        if(res == 1){
//            redisTemplate.expire(userId + "_" + oldPassword,1,TimeUnit.SECONDS);
//            redisTemplate.delete(userId + "_" + oldPassword);
//            System.out.println("修改密码：" + userId + " -- " + oldPassword + " to " + newPassword);
//            return new Result<>(200,"OK",true);
//        }else{
//            return new Result<>(400,"旧密码不正确",false);
//        }
        return new Result<>(200,"OK",true);
    }


    public int getArticleNumber(String userId) {
        return userDao.getArticleNumber(userId);
    }


    public int getQuestionNumber(String userId) {
        return userDao.getQuestionNumber(userId);
    }


    public int getChoiceNumber(String userId) {
        return userDao.getChoiceNumber(userId);
    }


    public int checkUser(String userId, String password) {
        return userDao.checkUser(userId,password) ;
    }

    public UserToken login(String userId, String password) {
        UserToken userToken;
        // 用redis在重置密碼時會有問題
//        String str = redisTemplate.opsForValue().get(userId+"_"+password);
//        if(str == null){
//            // 从数据库拿，放Redis里面
//            userToken = userDao.login(userId,password) ;
//            str = JSON.toJSONString(userToken);
//            redisTemplate.opsForValue().set(userId+"_"+password, str);
//            redisTemplate.expire(userId+"_"+password,1, TimeUnit.DAYS);
//
//        }else {
//            //从Redis拿
//            userToken = JSON.parseObject(str,UserToken.class);
//        }
        userToken = userDao.login(userId,password) ;
        return userToken;
    }

    public void register(String userId, String password) {
        User user = getUserInfoById(userId);
        // 查找用户id是否已经存在
        if(user != null) {
            // 抛出一个自定义的异常
            throw new ServiceException("用户id已存在，请联络助教或老师");
        }
        userDao.insertRegisterInfo(userId, password);
    }

    public UserToken checkUserToken(String userId, String password) {
        UserToken userToken;
        String str = redisTemplate.opsForValue().get(userId+"_"+password);
        if(str == null){
            // 从数据库拿，放Redis里面
            userToken = userDao.checkUserToken(userId,password) ;
            str = JSON.toJSONString(userToken);
            redisTemplate.opsForValue().set(userId+"_"+password, str);
            redisTemplate.expire(userId+"_"+password,1, TimeUnit.DAYS);
        }else {
            //从Redis拿
            userToken = JSON.parseObject(str,UserToken.class);
        }
        return userToken;
    }


    //  简化学生错误类型
    private String simplyErrContent(String contentErr) {
        // 创建具体错误类型和简化后错误类型的映射关系数组
        // TODO：通过cssError构造样式错误的ErrorMapping，加入到映射中。
        String[] styleErrors = {
                "粗细",
                "居中",
                "大小",
                "字体",
                "斜体",
                "黑体",
                "加粗",
                "px",
                "隶书",
                "黑圆点",
                "边框",
                "fontWeight",
                "宽度",
                "行高",
                "行内",
                "对齐方式"
        };
        List<ErrorMapping> mappings = new ArrayList<>();


        ErrorMapping[] specialMappingsArr = {
                // TODO: 当前特例表示，后续需要抽象成数据类型，统一错误说明和简写部分。
                // 实验十三部分
                new ErrorMapping("区间中", "文本错误"),
                new ErrorMapping("同时整除的整数的个数及累加和", "文本错误"),


                new ErrorMapping("相似度", "相似度不足"),

                new ErrorMapping("页面标题错误", "标题错"),
                new ErrorMapping("列表项符号未去除", "样式错"),
                new ErrorMapping("未设置浮动属性", "样式错"),


                new ErrorMapping("图片外无超链接", "结构错"),
                new ErrorMapping("未使用无序列表+超链接", "结构错"),
                new ErrorMapping("结构", "结构错"),
                new ErrorMapping("图层", "结构错"),
                // 特殊元素
                new ErrorMapping("链接", "链接错"),
                new ErrorMapping("图片", "图片错")
        };

        ErrorMapping[] commonMappingsArr = {
                new ErrorMapping("中文冒号","中文符号"),
                new ErrorMapping("缺失type", "缺失类型type设置"),

                new ErrorMapping("色", "颜色错"),

                //属性
                new ErrorMapping("属性", "标签属性错"),

                // 文本
                new ErrorMapping("文字", "文本错"),
                new ErrorMapping("文本", "文本错"),
                new ErrorMapping("方括号", "文本错"),
                new ErrorMapping("内容", "文本错"),

                // 缺失
                new ErrorMapping("找不到id", "id元素缺失"),

                new ErrorMapping("找不到", "元素缺失"),
                new ErrorMapping("未使用", "元素缺失"),
                new ErrorMapping("标签", "元素错")
        };


        Collections.addAll(mappings, specialMappingsArr);
        // 将样式错误加入映射
        for (String styleError : styleErrors) {
            mappings.add(new ErrorMapping(styleError, "样式错"));
        }
        Collections.addAll(mappings,commonMappingsArr);


        // 去掉字符串两端的方括号并分割成数组
        List<String> simpleErrList = getSimpleErrList(contentErr, mappings);

        // 将数组转为字符串，重新返回
        return "[" + String.join(",", simpleErrList) + "]";
    }

    @NotNull
    private static List<String> getSimpleErrList(String contentErr, List<ErrorMapping> mappings) {
        String[] errArr = contentErr.substring(1, contentErr.length() - 1).split(",");

        // 创建一个用于存储简化后错误信息的数组
        List<String> simpleErrList = new ArrayList<>();

        // 遍历原始数组，将具体的错误信息转化成错误类型
        for (String err : errArr) {
            String errText = err.trim().replaceAll("'", "");
            String simplifiedErr = null;

            // 根据映射关系进行匹配
            for (ErrorMapping mapping : mappings) {
                if (errText.contains(mapping.getPattern())) {
                    simplifiedErr = mapping.getSimpleErr();
                    break;
                }
            }

            // 如果找不到匹配的映射，保持原样
            if (simplifiedErr == null) {
                simplifiedErr = errText;
            }

            simpleErrList.add("'" + simplifiedErr + "'");
        }

        return simpleErrList;
    }
}

