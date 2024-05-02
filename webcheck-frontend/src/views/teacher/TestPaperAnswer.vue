<template>
  <div>
    <div>
      <el-input
        style="width: 200px"
        placeholder="查询学期"
        v-model="semester"
        @keyup.enter="load(1)"
      ></el-input>
      <el-button type="primary" style="margin-left: 10px" @click="load(1)"
        >查询</el-button
      >
      <el-button type="info" @click="reset">重置</el-button>
    </div>
    <div style="margin: 10px 0">
      <el-button type="primary" plain @click="handleAdd">新增</el-button>
      <el-button type="danger" plain @click="delBatch">批量删除</el-button>
    </div>
    <el-table
      :data="tableData"
      stripe
      :header-cell-style="{ backgroundColor: '#FFF7E8', color: '#666' }"
      @selection-change="handleSelectionChange"
    >
      <el-table-column
        type="selection"
        width="55"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="id"
        label="序号"
        width="70"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="semester"
        label="学期"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="description"
        label="概述"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="questionTotal"
        label="题目总数"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="judge"
        label="是否包含判断题"
        align="center"
      ></el-table-column>
      <el-table-column label="试卷图片" align="center">
        <template v-slot="scope">
          <div
            style="display: flex; justify-content: center; align-items: center"
          >
            <el-image
              style="width: 50px; height: 50px; border-radius: 50%"
              v-if="scope.row.paperImg"
              :src="scope.row.paperImg"
              :preview-src-list="[scope.row.paperImg]"
            ></el-image>
          </div>
        </template>
      </el-table-column>
      <el-table-column label="操作" align="center" width="280">
        <template v-slot="scope">
          <el-button size="mini" type="warning" plain @click="$router.push('/teacher/paperAnswerSetting?id=' + scope.row.id)"
            >答案设置</el-button
          >
          <el-button
            size="mini"
            type="primary"
            plain
            @click="handleEdit(scope.row)"
            >编辑</el-button
          >
          <el-button size="mini" type="danger" plain @click="del(scope.row.id)"
            >删除</el-button
          >
        </template>
      </el-table-column>
    </el-table>

    <div style="margin: 10px 0">
      <el-pagination
        @current-change="handleCurrentChange"
        :current-page="pageNum"
        :page-size="pageSize"
        @size-change="handleSizeChange"
        :page-sizes="[5, 6, 7, 8, 9, 10, 1000]"
        layout="sizes, total, prev, pager, next"
        :total="total"
      >
      </el-pagination>
    </div>

    <el-dialog title="试卷内容" v-model="fromVisible" width="50%">
      <el-form
        :model="form"
        label-width="90px"
        style="padding-right: 20px"
        :rules="rules"
        ref="formRef"
      >
        <el-form-item label="学期" prop="semester">
          <el-input v-model="form.semester" placeholder="学期"></el-input>
        </el-form-item>
        <el-form-item label="概述" prop="description">
          <el-input v-model="form.description" placeholder="概述"></el-input>
        </el-form-item>
        <el-form-item label="题目总数" prop="questionTotal">
          <el-input v-model="form.questionTotal" placeholder="题目总数" type="number"></el-input>
        </el-form-item>
        <el-form-item label="选择题分值" prop="selectPoint">
          <el-input v-model="form.selectPoint" placeholder="选择题分值" type="number"></el-input>
        </el-form-item>
        <el-form-item label="包含判断题" prop="judge">
          <el-select v-model="form.judge" placeholder="是否包含判断题" size="large">
            <el-option
              v-for="item in [true, false]"
              :key="item"
              :label="item"
              :value="item"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="判断题总数" prop="questionTotal" v-if="form.judge">
          <el-input v-model="form.judgeTotal" placeholder="判断题总数" type="number"></el-input>
        </el-form-item>
        <el-form-item label="判断题分值" prop="judgePoint" v-if="form.judge">
          <el-input v-model="form.judgePoint" placeholder="判断题分值" type="number"></el-input>
        </el-form-item>
        <el-form-item label="试卷">
          <el-upload
            :action="baseURL + '/file/upload'"
            v-model:file-list="fileList"
            list-type="picture"
            :on-success="handleAvatarSuccess"
          >
            <el-button type="primary">上传试卷</el-button>
          </el-upload>
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="fromVisible = false">取消</el-button>
        <el-button type="primary" @click="save">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import instance from "@/api/instance/javaserver";
export default {
  name: "QuizSetting",
  data() {
    return {
      tableData: [], // 所有的数据
      pageNum: 1, // 当前的页码
      pageSize: 10, // 每页显示的个数
      total: 0,
      semester: "",
      form: {},
      ids: [],
      fromVisible: false,
      fileList: [],
      rules: {
        name: [{ required: true, message: "请输入名字", trigger: "blur" }],
      },
      baseURL: ""
    };
  },
  created() {
    this.load();
    this.baseURL = instance.defaults.baseURL;
    console.log(this.baseURL)
  },
  methods: {
    handleAdd() {
      // 新增数据
      this.form = {}; // 新增数据的时候清空数据
      this.fromVisible = true; // 打开弹窗
      this.fileList = [];
      this.form.paperImg = null;
    },
    handleEdit(row) {
      // 编辑数据
      this.form = JSON.parse(JSON.stringify(row)); // 给form对象赋值注意要深拷贝数据
      this.fromVisible = true; // 打开弹窗
      this.fileList = [];
      this.form.paperImg = null;
    },
    save() {
      // 保存按钮触发的逻辑  它会触发新增或者更新
      this.$refs.formRef.validate((valid) => {
        if (valid) {
          instance({
            url: this.form.id ? "/paperAnswer/update" : "/paperAnswer/add",
            method: this.form.id ? "PUT" : "POST",
            data: this.form,
          }).then((res) => {
            if (res.status === 200) {
              // 表示成功保存
              this.$message.success("保存成功");
              this.load(1);
              this.fromVisible = false;
            } else {
              this.$message.error(res.message); // 弹出错误的信息
            }
          });
        }
      });
    },
    delBatch() {
      if (!this.ids.length) {
        this.$message.warning("请选择数据");
        return;
      }
      this.$confirm("您确认批量删除这些数据吗？", "确认删除", {
        confirmButtonText: "确定",
        cancelButtonText: "取消",
        type: "warning",
      })
        // eslint-disable-next-line no-unused-vars
        .then((response) => {
          instance
            .delete("/paperAnswer/delete/batch", { data: this.ids })
            .then((res) => {
              if (res.status === 200) {
                // 表示操作成功
                this.$message.success("操作成功");
                this.load(1);
              } else {
                this.$message.error(res.message); // 弹出错误的信息
              }
            });
        })
        .catch(() => {});
    },
    handleSelectionChange(rows) {
      // 当前选中的所有的行数据
      this.ids = rows.map((v) => v.id);
    },
    del(id) {
      this.$confirm("您确认删除吗？", "确认删除", {
        type: "warning",
        confirmButtonText: "确定",
        cancelButtonText: "取消",
      })
        // eslint-disable-next-line no-unused-vars
        .then((response) => {
          instance.delete("/paperAnswer/delete/" + id).then((res) => {
            if (res.status === 200) {
              // 表示操作成功
              this.$message.success("操作成功");
              this.load(1);
            } else {
              this.$message.error(res.message); // 弹出错误的信息
            }
          });
        })
        .catch(() => {});
    },
    reset() {
      this.semester = "";
      this.load();
    },
    load(pageNum) {
      // 分页查询
      if (pageNum) this.pageNum = pageNum;
      instance
        .get("/paperAnswer/selectByPage", {
          params: {
            pageNum: this.pageNum,
            pageSize: this.pageSize,
            semester: this.semester,
          },
        })
        .then((res) => {
          this.tableData = res.data.records;
          this.total = res.data.total;
        });
    },
    handleCurrentChange(pageNum) {
      this.load(pageNum);
    },
    handleSizeChange(val) {
      this.pageSize = val;
      this.load(1);
    },
    sendSaveRequest() {
      instance({
        url: this.form.id ? "/paperAnswer/update" : "/paperAnswer/add",
        method: this.form.id ? "PUT" : "POST",
        data: this.form,
      }).then((res) => {
        if (res.status === 200) {
          // 表示成功保存
          this.$message.success("保存成功");
          this.load(1);
          this.fromVisible = false;
        } else {
          this.$message.error(res.message); // 弹出错误的信息
        }
      });
    },
    // eslint-disable-next-line no-unused-vars
    handleAvatarSuccess(response, file, fileList) {
      // 把user的头像属性换成上传的图片的链接
      this.form.paperImg = response.data;
    },
  },
};
</script>

<script setup></script>

<style>
.el-tooltip__popper {
  max-width: 300px !important;
}
/* 隱藏數字輸入框的小箭頭 */
/* Chrome, Safari, Edge, Opera */
input[type="number"]::-webkit-outer-spin-button,
input[type="number"]::-webkit-inner-spin-button {
  -webkit-appearance: none;
  margin: 0;
}
/* Firefox */
input[type="number"] {
  -moz-appearance: textfield;
}
</style>
