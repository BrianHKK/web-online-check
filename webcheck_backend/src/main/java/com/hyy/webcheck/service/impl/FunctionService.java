package com.hyy.webcheck.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Function;
import com.hyy.webcheck.mapper.FunctionMapper;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class FunctionService extends ServiceImpl<FunctionMapper, Function> {

    @Resource
    FunctionMapper functionMapper;

}
