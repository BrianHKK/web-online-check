package com.hyy.webcheck.controller;

import com.hyy.webcheck.bean.AnswerImg;
import com.hyy.webcheck.bean.Img;
import com.hyy.webcheck.bean.user.UserToken;
import com.hyy.webcheck.config.Result;
import com.hyy.webcheck.service.impl.ImgService;
import com.hyy.webcheck.service.impl.UserService;
import io.swagger.annotations.Api;
import io.swagger.annotations.ApiImplicitParam;
import io.swagger.annotations.ApiImplicitParams;
import io.swagger.annotations.ApiOperation;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/img")
@CrossOrigin
@Api(value="图片管理",tags = {"图片管理接口"})
public class ImgController {
    @Autowired
    ImgService imgService;

    @Autowired
    UserService userService;

    @ApiOperation(value="获取图片列表")
    @ApiImplicitParams({
            @ApiImplicitParam(name = "canshow", value = "是否限制显示类型", required = false),
    })
    @GetMapping("/list")
    public Result<List<Img>> searchImgList(Integer canshow){
        return imgService.searchImgList(canshow);
    }

    @ApiOperation(value="上传图片链接")
    @PostMapping("/post")
    public Result<Boolean> postImg(Integer questionId,String url,String imgId){
        if(imgId == null || imgId.equals("null")){
            return imgService.addImg(questionId,url);
        }else{
            Integer id = Integer.parseInt(imgId);
            return imgService.updateImg(questionId,url,id);
        }
    }
    @ApiOperation(value="删除图片链接")
    @PostMapping("/delete")
    public Result<Boolean> deleteImg(Integer imgId,String userId,String password) {
        UserToken userToken = userService.checkUserToken(userId,password);
        if(userToken==null || userToken.getType() == 0){
            return new Result<>(500,"用户异常 或 权限不足",false);
        }else{
            return imgService.deleteImg(imgId);
        }
    }

    @ApiOperation(value="上传回答的图片截图base64")
    @PostMapping("/answer/post")
    public Result<Boolean> postAnswerImg(Integer answerId,String baseStr,Float similarity) {
        return imgService.postAnswerImg(answerId,baseStr,similarity);
    }

    @ApiOperation(value="获取答案的显示图片base64")
    @GetMapping("/answer/get")
    public Result<AnswerImg> getAnswerImg(Integer answerId) {
        return imgService.getAnswerImg(answerId);
    }

}

