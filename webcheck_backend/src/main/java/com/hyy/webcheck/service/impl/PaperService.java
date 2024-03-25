package com.hyy.webcheck.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Paper;
import com.hyy.webcheck.mapper.PaperMapper;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class PaperService extends ServiceImpl<PaperMapper, Paper> {

    @Resource
    PaperMapper paperMapper;

}
