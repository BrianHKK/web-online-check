package com.hyy.webcheck.service.impl;

import com.hyy.webcheck.bean.err.ErrResult;
import com.hyy.webcheck.bean.err.SimpleErr;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.ErrDao;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class ErrService {
    @Autowired
    ErrDao errDao;

    public Result<List<ErrResult>> getErrResultFromUid(String userId){
        List<ErrResult> res ;

        if(userId == null){
            return new Result<>(400,"学号不存在",null);
        }else{
            res = errDao.getErrResultFromUid(userId);
            return new Result<>(200,"查询成功",res);
        }
    }

    public SimpleErr getErrResultFromQUid(String userId, Integer questionId,Boolean showAll){
        if(userId == null || questionId == null){
            return null;
        }else{
            if (showAll == false || showAll == null){
                return errDao.getErrResultFromQUid(userId,questionId);
            }else{
                return errDao.getErrResultFromQUidByTeacher(userId,questionId);
            }
        }
    }

}
