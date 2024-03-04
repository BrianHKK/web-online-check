package com.hyy.webcheck;

import com.hyy.webcheck.service.impl.PythonService;

public class TestPythonService {

    public static void main(String[] args) {
        PythonService pythonService = new PythonService();

        for (int i = 0; i < 3; i++) {
            try {
                // 调用方法
                pythonService.sendJsonPostRequest("userId" + i, i,1024);

                // 延迟5秒
                Thread.sleep(5000);

            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
    }
}
