<template>
  <div>
    <div>
      <el-input
        style="width: 200px"
        placeholder="查询题目"
        v-model="topic"
        @keyup.enter="load(1)"
      ></el-input>
      <el-select
        style="margin: 0 5px; width: 180px"
        v-model="type"
        placeholder="选择题目类型"
        multiple
        collapse-tags
      >
        <el-option
          v-for="item in tags"
          :key="item.value"
          :value="item.value"
          :label="item.label"
        ></el-option>
      </el-select>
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
        :action="baseURL + '/quiz/import'"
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
      :header-cell-style="{ backgroundColor: 'aliceblue', color: '#666' }"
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
        prop="topic"
        label="题目"
        width="650"
        align="center"
      ></el-table-column>
      <el-table-column
        prop="type"
        label="题目类型"
        align="center"
        width="250"
        style="display: flex"
      >
        <template v-slot="scope">
          <span v-for="item in tags" :key="item.value">
            <el-tag
              style="margin: 0 5px"
              :type="item.color"
              v-if="scope.row.type.includes(item.value)"
            >
              {{ item.value }}
            </el-tag>
          </span>
          <!-- <el-tag
            style="margin: 0 5px"
            type="primary"
            v-if="scope.row.type.includes('HTML')"
            >HTML</el-tag
          >
          <el-tag
            style="margin: 0 5px"
            type="warning"
            v-if="scope.row.type.includes('CSS')"
            >CSS</el-tag
          >
          <el-tag
            style="margin: 0 5px"
            type="danger"
            v-if="scope.row.type.includes('JS')"
            >JS</el-tag
          >
          <el-tag
            style="margin: 0 5px"
            type="success"
            v-if="scope.row.type.includes('综合')"
            >综合</el-tag
          >
          <el-tag
            style="margin: 0 5px"
            type="info"
            v-if="
              !scope.row.type.includes('HTML') &&
              !scope.row.type.includes('CSS') &&
              !scope.row.type.includes('JS') &&
              !scope.row.type.includes('综合')
            "
            >其他</el-tag
          > -->
          <!-- <el-tag type="info" v-else>{{ scope.row.type }}</el-tag> -->
        </template>
      </el-table-column>
      <el-table-column
        prop="answer"
        label="答案"
        align="center"
        width="100"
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

    <el-dialog title="题目内容" v-model="formVisible" width="50%">
      <el-form
        :model="form"
        label-width="80px"
        style="padding-right: 20px"
        :rules="rules"
        ref="formRef"
      >
        <el-form-item label="题目" prop="topic">
          <el-input
            v-model="form.topic"
            placeholder="题目"
            type="textarea"
            :rows="6"
          ></el-input>
        </el-form-item>
        <el-form-item label="类型" prop="type">
          <el-select
            v-model="form.type"
            placeholder="类型"
            size="large"
            multiple
            collapse-tags
          >
            <el-option
              v-for="item in tags"
              :key="item.value"
              :label="item.label"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="答案" prop="answer">
          <el-input v-model="form.answer" placeholder="答案"></el-input>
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
  name: "QuizSetting",
  data() {
    return {
      tableData: [], // 所有的数据
      pageNum: 1, // 当前的页码
      pageSize: 10, // 每页显示的个数
      total: 0,
      topic: "",
      type: [],
      form: {},
      ids: [],
      formVisible: false,
      tags: [],
      baseURL: "",
      opt: [
        {
          value: null,
          label: null,
        },
      ],

      rules: {
        topic: [{ required: true, message: "请输入题目", trigger: "blur" }],
        type: [{ required: true, message: "请选择类型", trigger: "blur" }],
        answer: [{ required: true, message: "请输入答案", trigger: "blur" }],
      },
    };
  },
  created() {
    this.baseURL = instance.defaults.baseURL;
    this.load();
    instance.get("/tag/selectAll").then((res) => {
      this.tags = res.data;
      // 转换数组格式
      // eslint-disable-next-line no-unused-vars
      this.tags = Array.from(this.tags).map((item, index) => ({
        value: item.name,
        label: item.name,
        color: item.color,
      }));
      console.log(this.tags);
    });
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
      this.form.type = this.form.type.split(",");
      this.formVisible = true; // 打开弹窗
    },
    save() {
      // 保存按钮触发的逻辑  它会触发新增或者更新
      this.$refs.formRef.validate((valid) => {
        if (valid) {
          let types = this.form.type.join(",");
          this.form.type = types;
          instance({
            url: this.form.id ? "/quiz/update" : "/quiz/add",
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
            .delete("/quiz/delete/batch", { data: this.ids })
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
          instance.delete("/quiz/delete/" + id).then((res) => {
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
      this.topic = "";
      this.type = [];
      this.load();
    },
    load(pageNum) {
      // 分页查询
      if (pageNum) this.pageNum = pageNum;
      let types = this.type.join(",");
      instance
        .get("/quiz/selectByPage", {
          params: {
            pageNum: this.pageNum,
            pageSize: this.pageSize,
            topic: this.topic,
            type: types,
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
        let types = this.type.join(",");
        window.open(
          instance.defaults.baseURL +
            "/quiz/export?&topic=" +
            this.topic +
            "&type=" +
            types
        );
      } else {
        // [1,2,3] => '1,2,3'
        let idStr = this.ids.join(",");
        window.open(instance.defaults.baseURL + "/quiz/export?&ids=" + idStr);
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
