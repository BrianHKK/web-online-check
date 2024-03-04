package com.hyy.webcheck.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Quiz;
import com.hyy.webcheck.mapper.QuizMapper;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class QuizService extends ServiceImpl<QuizMapper, Quiz> {

    @Resource
    QuizMapper quizMapper;

}
