package com.hyy.webcheck.service.impl;

import io.swagger.models.auth.In;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Service;
import java.net.HttpURLConnection;
import java.net.URL;
import java.io.OutputStream;
import java.io.OutputStreamWriter;
import java.io.BufferedReader;
import java.io.InputStreamReader;

@Service
public class PythonService {

    String check_server_url = "http://localhost:5540";

    @Async
    public void sendJsonPostRequest(String userId, Integer questionId, Integer screenWidth) {
        try {
            // 构建URL
            URL url = new URL(check_server_url + "/check_queue");

            // 打开连接
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();

            // 设置请求方法为POST
            connection.setRequestMethod("POST");

            // 设置Content-Type为application/json
            connection.setRequestProperty("Content-Type", "application/json");

            // 启用输入和输出流
            connection.setDoOutput(true);

            // 构建JSON请求体
//            String jsonInputString = "{\"userId\": \"" + userId + "\", \"questionId\": " + questionId + "}";
            // 构建JSON请求体
            String jsonInputString = "{\"userId\": \"" + userId + "\", \"questionId\": " + questionId;

            if (screenWidth != null) {
                jsonInputString += ", \"screenWidth\": " + screenWidth;
                System.out.println("append:" + screenWidth);
            }

            jsonInputString += "}";



            // 发送JSON请求
            OutputStream outputStream = connection.getOutputStream();
            OutputStreamWriter outputStreamWriter = new OutputStreamWriter(outputStream);
            outputStreamWriter.write(jsonInputString);
            outputStreamWriter.flush();
            outputStreamWriter.close();
            outputStream.close();

            // 获取响应内容
            BufferedReader in = new BufferedReader(new InputStreamReader(connection.getInputStream()));
            String inputLine;
            StringBuilder content = new StringBuilder();
            while ((inputLine = in.readLine()) != null) {
                content.append(inputLine);
            }
            in.close();

            // 输出响应内容到控制台
            System.out.println("响应内容：" + content.toString());

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    @Async
    public void processPythonScript(String userId, Integer questionId) {
        // 调用Python脚本的逻辑在这里执行
        try {
            // 创建Python脚本调用的命令
            String command = "python scripts/your_script.py " + userId + " " + questionId;
            System.out.println(command);
            // 执行Python脚本
            Process process = Runtime.getRuntime().exec(command);

            // 等待脚本执行完成
            int exitCode = process.waitFor();
            if (exitCode == 0) {
                System.out.println("Python脚本执行成功");
            } else {
                System.err.println("Python脚本执行失败");
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
