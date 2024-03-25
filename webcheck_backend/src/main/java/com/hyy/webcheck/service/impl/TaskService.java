package com.hyy.webcheck.service.impl;

import cn.hutool.core.util.StrUtil;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.service.impl.ServiceImpl;
import com.hyy.webcheck.bean.Task;
import com.hyy.webcheck.mapper.TaskMapper;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;

@Service
public class TaskService extends ServiceImpl<TaskMapper, Task> {

    @Resource
    TaskMapper taskMapper;
}
