package com.hyy.webcheck.bean.err;

import lombok.Data;
import lombok.Getter;

@Getter
@Data
public class ErrorMapping {

    private  String pattern;
    private  String simpleErr;

    public ErrorMapping(String pattern, String simpleErr) {
        this.pattern = pattern;
        this.simpleErr = simpleErr;
    }

}