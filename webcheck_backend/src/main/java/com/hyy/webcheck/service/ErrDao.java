package com.hyy.webcheck.service;


import com.hyy.webcheck.bean.err.ErrResult;
import com.hyy.webcheck.bean.err.SimpleErr;
import org.apache.ibatis.annotations.Param;
import org.springframework.stereotype.Repository;

import java.util.List;



@Repository
public interface ErrDao {

    List<ErrResult> getErrResultFromUid(@Param("userId") String userId);

    SimpleErr getErrResultFromQUid(@Param("userId") String userId, @Param("questionId") Integer questionId);

    SimpleErr getErrResultFromQUidByTeacher(@Param("userId") String userId, @Param("questionId") Integer questionId);


}
