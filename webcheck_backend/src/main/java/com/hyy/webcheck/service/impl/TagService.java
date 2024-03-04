package com.hyy.webcheck.service.impl;

import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Tag;
import com.hyy.webcheck.mapper.TagMapper;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class TagService extends ServiceImpl<TagMapper, Tag> {

    @Resource
    TagMapper tagMapper;

}
