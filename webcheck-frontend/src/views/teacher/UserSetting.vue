<template>
  <div>
    <div>
      <el-input
        style="width: 200px"
        placeholder="查询用户ID"
        v-model="user_id"
        @keyup.enter="load(1)"
      ></el-input>
      <el-input
        style="margin: 0 0 0 5px; width: 200px"
        placeholder="查询名字"
        v-model="username"
        @keyup.enter="load(1)"
      ></el-input>
      <el-input
        style="margin: 0 5px; width: 200px"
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
      <el-button color="#4caf50" plain @click="handleExport"
        >批量导出</el-button
      >
      <el-upload
        :action="baseURL + '/user/import'"
        :headers="{}"
        :on-success="handleImport"
        style="display: inline-block; margin-left: 10px"
        :show-file-list="false"
      >
        <el-button color="#4caf50" plain>批量导入</el-button>
      </el-upload>
    </div>
    <el-table
      :data="tableData"
      stripe
      :header-cell-style="{ backgroundColor: '#F2FFF2', color: '#666' }"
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
        prop="userId"
        label="用户ID"
        width="250"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="username"
        label="名字"
        align="center"
        width="250"
      ></el-table-column>
      <el-table-column
        prop="type"
        label="用户类型"
        align="center"
        width="200"
      ></el-table-column>
      <el-table-column
        prop="semester"
        label="学期"
        align="center"
        width="200"
      ></el-table-column>
      <el-table-column label="操作" align="center" width="280">
        <template v-slot="scope">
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
          <el-button
            size="mini"
            type="warning"
            plain
            @click="resetPassword(scope.row.id, scope.row.username)"
            >重置密码</el-button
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

    <el-dialog title="用户信息" v-model="formVisible" width="50%">
      <el-form
        :model="form"
        label-width="80px"
        style="padding-right: 20px"
        :rules="rules"
        ref="formRef"
      >
        <el-form-item label="用户ID" prop="userId">
          <el-input v-model="form.userId" placeholder="用户ID"></el-input>
        </el-form-item>
        <el-form-item label="名字" prop="username">
          <el-input v-model="form.username" placeholder="名字"></el-input>
        </el-form-item>
        <el-form-item label="学期" prop="semester">
          <el-input v-model="form.semester" placeholder="学期"></el-input>
        </el-form-item>
        <el-form-item label="类型" prop="type">
          <el-select v-model="form.type" placeholder="类型" size="large">
            <el-option
              v-for="item in [0, 1]"
              :key="item"
              :label="item"
              :value="item"
            />
          </el-select>
        </el-form-item>
        <div style="margin-left: 10px">
          <el-icon style="color: orange;"><Warning /></el-icon> 新增用户密码默认为123456
        </div>
      </el-form>

      <template #footer>
        <el-button @click="formVisible = false">取消</el-button>
        <el-button type="primary" @click="save">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script>
import instance from "@/api/instance/javaserver";
export default {
  name: "userSetting",
  data() {
    return {
      tableData: [], // 所有的数据
      pageNum: 1, // 当前的页码
      pageSize: 10, // 每页显示的个数
      total: 0,
      user_id: "",
      username: "",
      semester: "",
      form: {},
      ids: [],
      formVisible: false,
      baseURL: "",
      opt: [
        {
          value: null,
          label: null,
        },
      ],
      rules: {
        userId: [{ required: true, message: "请输入用户ID", trigger: "blur" }],
        username: [{ required: true, message: "请输入名字", trigger: "blur" }],
      },
    };
  },
  created() {
    this.baseURL = instance.defaults.baseURL;
    console.log(this.baseURL);
    this.load();
  },
  methods: {
    handleAdd() {
      // 新增数据
      this.form = {}; // 新增数据的时候清空数据
      this.formVisible = true; // 打开弹窗
    },
    handleEdit(row) {
      // 编辑数据
      this.form = JSON.parse(JSON.stringify(row)); // 给form对象赋值注意要深拷贝数据
      this.formVisible = true; // 打开弹窗
    },
    save() {
      // 保存按钮触发的逻辑  它会触发新增或者更新
      this.$refs.formRef.validate((valid) => {
        if (valid) {
          instance({
            url: this.form.id ? "/user/update" : "/user/add",
            method: this.form.id ? "PUT" : "POST",
            data: this.form,
          }).then((res) => {
            if (res.status === 200) {
              // 表示成功保存
              this.$message.success("保存成功");
              this.load(1);
              this.formVisible = false;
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
            .delete("/user/delete/batch", { data: this.ids })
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
      this.$confirm("您确定删除吗？", "确认删除", {
        type: "warning",
        confirmButtonText: "确定",
        cancelButtonText: "取消",
      })
        // eslint-disable-next-line no-unused-vars
        .then((response) => {
          instance.delete("/user/delete/" + id).then((res) => {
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
    resetPassword(id, name) {
      this.$confirm(
        "您确定要为 " + name + " 重置密码吗？<br>默认重置为123456",
        "确认重置",
        {
          type: "warning",
          confirmButtonText: "确定",
          cancelButtonText: "取消",
          dangerouslyUseHTMLString: true,
        }
      )
        // eslint-disable-next-line no-unused-vars
        .then((response) => {
          instance.put("/user/resetPassword/" + id).then((res) => {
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
      this.user_id = "";
      this.username = "";
      this.semester = "";
      this.load();
    },
    load(pageNum) {
      // 分页查询
      if (pageNum) this.pageNum = pageNum;
      instance
        .get("/user/selectByPage", {
          params: {
            pageNum: this.pageNum,
            pageSize: this.pageSize,
            user_id: this.user_id,
            username: this.username,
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
    // eslint-disable-next-line no-unused-vars
    handleImport(res, file, fileList) {
      if (res.status === 200) {
        this.$message.success("操作成功");
        this.load(1);
      } else {
        this.$message.error(res.msg);
      }
    },
    handleExport() {
      // 批量导出数据
      if (!this.ids.length) {
        window.open(
          this.baseURL +
            "/user/export?&user_id=" +
            this.user_id +
            "&username=" +
            this.username +
            "&semester=" +
            this.semester
        );
      } else {
        // [1,2,3] => '1,2,3'
        let idStr = this.ids.join(",");
        window.open(this.baseURL + "/user/export?&ids=" + idStr);
      }
    },
  },
};
</script>

<style>
.el-tooltip__popper {
  max-width: 300px !important;
}
.el-table .cell {
  white-space: pre-wrap; /*文本换行*/
}
</style>
