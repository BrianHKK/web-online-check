package com.hyy.webcheck.controller;

import cn.hutool.core.collection.CollectionUtil;
import cn.hutool.core.util.StrUtil;
import cn.hutool.poi.excel.ExcelReader;
import cn.hutool.poi.excel.ExcelUtil;
import cn.hutool.poi.excel.ExcelWriter;
import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;
import com.hyy.webcheck.bean.*;
import com.hyy.webcheck.bean.user.PasswordUpdateRequest;
import com.hyy.webcheck.bean.user.User;
import com.hyy.webcheck.bean.user.UserScore;
import com.hyy.webcheck.bean.user.UserToken;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.exception.ServiceException;
import com.hyy.webcheck.service.impl.CurrentSemester;
import com.hyy.webcheck.service.impl.UserService;
import com.hyy.webcheck.utils.JwtTokenUtil;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import javax.annotation.Resource;
import javax.servlet.ServletOutputStream;
import javax.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.net.URLEncoder;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

@RestController
@RequestMapping("/user")
@CrossOrigin
@Api(value = "用户管理", tags = {"用户管理接口"})
public class UserController {

    @Resource
    UserService userService;

    @Autowired
    private CurrentSemester currentSemester;

    @Autowired
    private JwtTokenUtil jwtTokenUtil;

    @ApiOperation(value = "获取所有的学号")
    @GetMapping("/getAllUserId")
    public List<String> getAllUserId() {
        return userService.getAllUserId();
    }

    @ApiOperation(value = "根据学号获取学生信息")
    @GetMapping("/getUserInfo")
    public User getUserInfoById(String userId) {
        return userService.getUserInfoById(userId);
    }


    @ApiOperation(value = "获取全部学生的成绩")
    @GetMapping("/get/scores")
    public Result<List<UserScore>> getAllStudentScore() {
        Result<List<UserScore>> res = new Result<>(200, "查询成功", userService.getAllStudentScore());
        return res;
    }

    @ApiOperation(value = "获取全部学生的提交列表")
    @GetMapping("/get/submit-list")
    public Result<CSVData> getAllStudentSubmitList() {
        Result<CSVData> res = new Result<>(200, "查询成功", userService.getCSVData());
        return res;
    }


//    @ApiOperation(value="获取单个学生的成绩")
//    @GetMapping ("/get/score")
//    public Result<UserScore> getStudentScoreById (String userId,String username,String password) {
//        System.out.println("获取单个学生的成绩：" + userId);
//        if (userService.checkUser(userId,password) > 0 ){
//            return new Result<>(200,"查询成功",userService.getStudentScoreById(userId,username));
//        }
//        return new Result<>(400,"暂无学生数据",null);
//    }


    @ApiOperation(value = "获取单个学生的成绩")
    @GetMapping("/get/score")
    public Result<UserScore> getStudentScoreById(@RequestHeader("token") String tokenHeader, String userId, String username) {
        if (jwtTokenUtil.validateToken(tokenHeader)) {
            String tokenUserId = jwtTokenUtil.getUserIdFromToken(tokenHeader);
            Integer userType = jwtTokenUtil.getUserTypeFromToken(tokenHeader);
            System.out.println("token 校验成功！" + tokenUserId + userType.toString());
            // 检查 Token 中的 userId 是否与请求中的 userId 匹配
            if (userType == 0) {
                // 学生 只能查询自己的
                if (tokenUserId.equals(userId)) {
                    return new Result<>(200, "(学生)查询成功", userService.getStudentScoreById(userId, username,userType));
                } else {
                    return new Result<>(400, "Token中的userId与请求不匹配", null);
                }
            } else if (userType == 1) {
                // 老师用户
                // 执行老师用户的逻辑
                return new Result<>(200, "（老师）查询成功", userService.getStudentScoreById(userId, username,userType));
            }
        } else {
            return new Result<>(401, "无效的Token", null);
        }

        return new Result<>(400, "暂无学生数据", null);
    }


    @ApiOperation(value = "增加登录账号（废弃）")
    @PostMapping("/postLoginInfo")
    public String insertLoginInfo(String userId, String password) {
        return userService.insertLoginInfo(userId, password) ? "OK" : "FAIL";
    }


    @ApiOperation(value = "上传头像（废弃）")
    @PostMapping("/postAvatar")
    public String updateAvatarUrl(String userId, String avatar) {
        return userService.updateAvatarUrl(userId, avatar) ? "OK" : "FAIL";
    }

    @ApiOperation(value = "更新邮箱（废弃）")
    @PostMapping("/postEmail")
    public String updateEmail(String userId, String email) {
        return userService.updateEmail(userId, email) ? "OK" : "FAIL";
    }


    @ApiOperation(value = "更新个人介绍（废弃）")
    @PostMapping("/postDes")
    public String updateDescription(String userId, String description) {
        return userService.updateDescription(userId, description) ? "OK" : "FAIL";
    }


    @ApiOperation(value = "更新用户名")
    @PostMapping("/postName")
    public Result<User> updateUsername(@RequestBody User user) {
        String userId = user.getUserId();
        String username = user.getUsername();
        userService.updateUsername(userId, username);
        return new Result<>(200, "操作成功", null);
    }

    @ApiOperation(value = "更新用户背景（废弃）")
    @PostMapping("/postBackground")
    public String updateBackground(String userId, String background) {
        return userService.updateBackground(userId, background) ? "OK" : "FAIL";
    }

    @ApiOperation(value = "检查是否存在该用户")
    @PostMapping("/check")
    public String checkUser(String userId, String password) {
        return userService.checkUser(userId, password) == 1 ? "OK" : "FAIL";
    }

    @ApiOperation(value = "校验登录")
    @PostMapping("/login")
    public Result<UserToken> login(@RequestParam String userId, @RequestParam String password) {
        // 根据userId和password进行用户校验，校验成功返回UserToken对象
        UserToken userToken = userService.login(userId, password);

        if (userToken == null) {
            return new Result<>(400, "用户名或密码错误", null);
        } else if(userToken.getSemester() == null ||  (!userToken.getSemester().equals(currentSemester.getSemester()))){
            return new Result<>(400, "用户学期非当前学期", null);
        }
        else {
            String token = jwtTokenUtil.generateToken(userToken.getUserName(), userToken.getUserId(), userToken.getType());
            userToken.setToken(token);
            return new Result<>(200, "登录成功", userToken);
        }
    }


    @ApiOperation(value = "校验学号和姓名")
    @PostMapping("/check-token")
    public UserToken checkUserToken(String userId, String password) throws Exception {
        UserToken userToken = userService.checkUserToken(userId, password);
        if (userToken == null) {
            throw new Exception("用户(" + userId + ")与密码(" + password + ")不匹配");
        }
        return userToken;
    }

//    @PostMapping("/postPassword")
//    public String updatePassword(String userId, String password) {
//        return userService.updatePassword(userId, password) ? "OK" : "FAIL";
//    }

    @ApiOperation(value = "更新密码")
    @PostMapping("/updatePassword")
    public Result<Boolean> updatePassword(@RequestBody PasswordUpdateRequest request) {
        User user = selectByUserId(request.getUserId());
        if(!user.getPassword().equals(request.getOldPassword())) {
            throw new ServiceException("旧密码不正确");
        }
        return userService.updatePassword(request.getUserId(), request.getOldPassword(), request.getNewPassword());
    }

    // new
    @ApiOperation(value = "校验注册")
    @PostMapping("/register")
    public Result<User> register(@RequestParam String userId, @RequestParam String password) {
        if(userId.isBlank() || password.isBlank()) {
            throw new ServiceException("用户名或密码不能为空");
        }
        userService.register(userId, password);
        return new Result<>(200, "注册成功", null);
    }

    // my-batis-plus
    @PostMapping("/add")
    public Result<User> add(@RequestBody User user){
        try {
            userService.save(user);
        } catch (Exception e) {
            if(e instanceof DuplicateKeyException) {
                return new Result<>(500, "插入数据库错误", null);
            } else {
                return new Result<>(500, "系统错误", null);
            }
        }
        return new Result<>(200, "操作成功", null);
    }

    @PutMapping("/update")
    public Result<User> update(@RequestBody User user) {
        userService.updateById(user);
        return new Result<>(200, "操作成功", null);
    }

    @DeleteMapping("/delete/{id}")
    public Result<User> delete(@PathVariable Integer id) {
        userService.removeById(id);
        return new Result<>(200, "操作成功", null);
    }


    @DeleteMapping("/delete/batch")
    public Result<User> batchDelete(@RequestBody List<Integer> ids) {  //  [7, 8]
        userService.removeBatchByIds(ids);
        return new Result<>(200, "操作成功", null);
    }

    @GetMapping("/selectAll")
    public Result<List<User>> selectAll() {
        List<User> userList = userService.list(new QueryWrapper<User>());  // select * from user order by id desc
        return new Result<>(200, "操作成功", userList);
    }

    @GetMapping("/selectById/{id}")
    public Result<User> selectById(@PathVariable Integer id) {
        User user = userService.getById(id);
        return new Result<>(200, "操作成功", user);
    }

    @GetMapping("/selectByUserId")
    public User selectByUserId(String user_id) {
        QueryWrapper<User> queryWrapper = new QueryWrapper<User>();
        queryWrapper.eq(StrUtil.isNotBlank(user_id), "user_id", user_id);
        // select * from User where user_id = '#{user_id}'
        User user = userService.getOne(queryWrapper);
        return user;
    }

    /**
     * 多条件模糊查询用户信息
     * pageNum 当前的页码
     * pageSize 每页查询的个数
     */
    @GetMapping("/selectByPage")
    public Result<Page<User>> selectByPage(@RequestParam Integer pageNum,
                                          @RequestParam Integer pageSize,
                                          @RequestParam String user_id,
                                          @RequestParam String username,
                                          @RequestParam String semester) {
        QueryWrapper<User> queryWrapper = new QueryWrapper<User>();
        queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
        queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
        queryWrapper.like(StrUtil.isNotBlank(semester), "semester", semester);
        // select * from user where topic like '%#{name}%'
        Page<User> page = userService.page(new Page<>(pageNum, pageSize), queryWrapper);
        return new Result<>(200, "操作成功", page);
    }

    @GetMapping("/export")
    public void exportData(@RequestParam(required = false) String user_id,
                           @RequestParam(required = false) String username,
                           @RequestParam(required = false) String semester,
                           @RequestParam(required = false) String ids,  //   1,2,3,4,5
                           HttpServletResponse response) throws IOException {
        ExcelWriter writer = ExcelUtil.getWriter(true);

        List<User> list;
        QueryWrapper<User> queryWrapper = new QueryWrapper<>();
        if (StrUtil.isNotBlank(ids)) {     // ["1", "2", "3"]   => [1,2,3]
            List<Integer> idsArr1 = Arrays.stream(ids.split(",")).map(Integer::valueOf).collect(Collectors.toList());
            queryWrapper.in("id", idsArr1);
        } else {
            // 第一种全部导出或者条件导出
            queryWrapper.like(StrUtil.isNotBlank(user_id), "user_id", user_id);
            queryWrapper.like(StrUtil.isNotBlank(username), "username", username);
            queryWrapper.like(StrUtil.isNotBlank(semester), "semester", semester);
        }
        list = userService.list(queryWrapper);   // 查询出当前User表的所有数据
        writer.write(list, true);

        response.setContentType("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;charset=utf-8");
        response.setHeader("Content-Disposition", "attachment;filename=" + URLEncoder.encode("用户信息表", "UTF-8") + ".xlsx");
        ServletOutputStream outputStream = response.getOutputStream();
        writer.flush(outputStream, true);
        writer.close();
        outputStream.flush();
        outputStream.close();
    }

    @PostMapping("/import")
    public Result importData(MultipartFile file) throws IOException {
        ExcelReader reader = ExcelUtil.getReader(file.getInputStream());
        List<User> userList = reader.readAll(User.class);
        // 如果userId已经存在，则移除该用户
        userList.removeIf(user -> selectByUserId(user.getUserId()) != null);
        // 写入数据到数据库
        try {
            if(!userList.isEmpty()) {
                userService.saveBatch(userList);
            }
        } catch (Exception e) {
            e.printStackTrace();
            return new Result<>(500, "数据批量导入错误", null);
        }
        return new Result<>(200, "操作成功", null);
    }

    @PutMapping("/resetPassword/{id}")
    public Result<User> update(@PathVariable Integer id) {
        User user = userService.getById(id);
        user.setPassword("e10adc3949ba59abbe56e057f20f883e"); // 重置密码为123456
        userService.updateById(user);
        return new Result<>(200, "操作成功", null);
    }

    @GetMapping("/CheckUserId/{user_id}")
    public Result<Boolean> CheckUserId(@PathVariable String user_id) {
        QueryWrapper<User> queryWrapper = new QueryWrapper<User>();
        queryWrapper.eq(StrUtil.isNotBlank(user_id), "user_id", user_id);
        List<User> tasks = userService.list(queryWrapper);
        if(tasks.isEmpty()) {
            return new Result<>(200, "操作成功", false);
        }
        return new Result<>(200, "操作成功", true);
    }

    @GetMapping("/CheckUsername/{username}")
    public Result<Boolean> CheckUsername(@PathVariable String username) {
        QueryWrapper<User> queryWrapper = new QueryWrapper<User>();
        queryWrapper.eq(StrUtil.isNotBlank(username), "username", username);
        List<User> tasks = userService.list(queryWrapper);
        if(tasks.isEmpty()) {
            return new Result<>(200, "操作成功", false);
        }
        return new Result<>(200, "操作成功", true);
    }

}
