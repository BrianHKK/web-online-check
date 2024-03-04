package com.hyy.webcheck.exception;

import com.hyy.webcheck.config.Result;
import org.springframework.web.bind.annotation.ControllerAdvice;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.ResponseBody;

@ControllerAdvice
public class GlobalException {

    @ExceptionHandler(ServiceException.class)
    @ResponseBody // 把Java對象轉成Json
    public Result serviceException(ServiceException e) {
        return new Result<>(e.getCode(), e.getMessage(), null);
    }

    @ExceptionHandler(Exception.class)
    @ResponseBody // 把Java對象轉成Json
    public Result globalException(ServiceException e) {
        e.printStackTrace();
        return new Result<>(500, "系统错误", null);
    }
}