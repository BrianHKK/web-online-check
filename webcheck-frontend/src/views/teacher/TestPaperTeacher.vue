<template>
  <div>
    <div>
      <el-input
        style="width: 150px"
        placeholder="查询用户ID"
        v-model="user_id"
        @keyup.enter="load(1)"
      ></el-input>
      <el-input
        style="margin: 0 0 0 5px; width: 150px"
        placeholder="查询名字"
        v-model="username"
        @keyup.enter="load(1)"
      ></el-input>
      <el-input
        style="margin: 0 0 0 5px; width: 150px"
        placeholder="查询学期"
        v-model="semester"
        @keyup.enter="load(1)"
      ></el-input>
      <el-input
        style="margin: 0 0 0 5px; width: 150px"
        placeholder="查询概述"
        v-model="description"
        @keyup.enter="load(1)"
      ></el-input>
      <el-button type="primary" style="margin-left: 10px" @click="load(1)"
        >查询</el-button
      >
      <el-button type="info" @click="reset">重置</el-button>
    </div>
    <div style="margin: 10px 0">
      <el-button type="danger" plain @click="delBatch">批量删除</el-button>
      <el-button color="#4caf50" plain @click="handleExport"
        >批量导出</el-button
      >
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
        prop="userId"
        label="用户ID"
        width="140"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="username"
        label="姓名"
        width="120"
        align="center"
      ></el-table-column>
      <el-table-column label="上传图片" align="center" width="120">
        <template v-slot="scope">
          <div
            style="display: flex; justify-content: center; align-items: center"
          >
            <el-image
              style="width: 50px; height: 50px; border-radius: 50%"
              v-if="scope.row.picture"
              :src="scope.row.picture"
              :preview-src-list="[scope.row.picture]"
            ></el-image>
          </div>
        </template>
      </el-table-column>
      <el-table-column label="识别结果" align="center" width="120">
        <template v-slot="scope">
          <div
            style="display: flex; justify-content: center; align-items: center"
          >
            <el-image
              style="width: 50px; height: 50px; border-radius: 50%"
              v-if="scope.row.result"
              :src="scope.row.result"
              :preview-src-list="[scope.row.result]"
            ></el-image>
          </div>
        </template>
      </el-table-column>
      <el-table-column label="结果数组" align="center" width="120">
        <template v-slot="scope">
          <div
            style="display: flex; justify-content: center; align-items: center"
          >
            <el-image
              style="width: 50px; height: 50px; border-radius: 50%"
              v-if="scope.row.array"
              :src="scope.row.array"
              :preview-src-list="[scope.row.array]"
            ></el-image>
          </div>
        </template>
      </el-table-column>
      <el-table-column
        prop="score"
        label="得分"
        align="center"
        width="60"
      ></el-table-column>
      <el-table-column
        prop="fullScore"
        label="总分"
        align="center"
        width="60"
      ></el-table-column>
      <el-table-column
        prop="semester"
        label="学期"
        width="120"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="description"
        label="概述"
        width="150"
        align="center"
      ></el-table-column>
      <el-table-column label="操作" align="center" width="180">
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

    <el-dialog title="试卷信息" v-model="formVisible" width="50%">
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
        <el-form-item label="得分" prop="score">
          <el-input v-model="form.score" placeholder="得分"></el-input>
        </el-form-item>
        <el-form-item label="总分" prop="score">
          <el-input v-model="form.fullScore" placeholder="总分"></el-input>
        </el-form-item>
        <el-form-item label="学期" prop="semester">
          <el-input v-model="form.semester" placeholder="学期"></el-input>
        </el-form-item>
        <el-form-item label="概述" prop="description">
          <el-input v-model="form.description" placeholder="概述"></el-input>
        </el-form-item>
        <el-form-item label="答案" prop="answer">
          <el-input v-model="form.answer" placeholder="答案"></el-input>
        </el-form-item>
        <el-form-item label="正确题号" prop="correct">
          <el-input v-model="form.correct" placeholder="正确题号"></el-input>
        </el-form-item>
        <el-form-item label="错误题号" prop="wrong">
          <el-input v-model="form.wrong" placeholder="错误题号"></el-input>
        </el-form-item>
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
  data() {
    return {
      tableData: [], // 所有的数据
      pageNum: 1, // 当前的页码
      pageSize: 10, // 每页显示的个数
      total: 0,
      user_id: "",
      username: "",
      semester: "",
      description: "",
      form: {},
      ids: [],
      formVisible: false,
    };
  },
  created() {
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
            url: this.form.id ? "/paper/update" : "/paper/add",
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
            .delete("/paper/delete/batch", { data: this.ids })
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
          instance.delete("/paper/delete/" + id).then((res) => {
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
      this.description = "";
      this.load();
    },
    load(pageNum) {
      // 分页查询
      if (pageNum) this.pageNum = pageNum;
      instance
        .get("/paper/selectByPage", {
          params: {
            pageNum: this.pageNum,
            pageSize: this.pageSize,
            user_id: this.user_id,
            username: this.username,
            semester: this.semester,
            description: this.description,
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
    handleExport() {
      // 批量导出数据
      if (!this.ids.length) {
        window.open(
          instance.defaults.baseURL +
            "/paper/export?&user_id=" +
            this.user_id +
            "&username=" +
            this.username +
            "&semester=" +
            this.semester +
            "&description=" +
            this.description
        );
      } else {
        // [1,2,3] => '1,2,3'
        let idStr = this.ids.join(",");
        window.open(
          instance.defaults.baseURL +
            "/paper/export?&ids=" +
            idStr +
            "&user_id=" +
            this.user_id +
            "&username=" +
            this.username +
            "&semester=" +
            this.semester +
            "&description=" +
            this.description
        );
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
