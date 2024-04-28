<template>
  <el-row>
    <h2>{{ this.semester }}学期{{ this.description }}</h2>
  </el-row>
  <h3>答案设置</h3>
  <el-form
    :model="form"
    label-width="80px"
    :rules="rules"
    ref="formRef"
    :inline="true"
  >
    <el-row>
      <el-form-item label="快速设置">
        <el-input
          v-model="form.answer"
          placeholder="答案"
          style="width: 600px; margin-right: 10px"
        ></el-input>
        <el-button type="primary" @click="cut">切分</el-button>
      </el-form-item>
    </el-row>
    <el-form-item
      v-for="index in questionTotal"
      :key="index"
      :label="`第${index}题`"
      :prop="`q[${index}]`"
      style="width: 240px"
    >
      <el-input
        v-model="form.q[index]"
        :placeholder="`第${index}题`"
        :rules="[{ required: true, message: '请输入答案', trigger: 'blur' }]"
      ></el-input>
    </el-form-item>
  </el-form>
  <el-button type="info" @click="reset">重置</el-button>
  <el-button type="primary" @click="save">保存</el-button>
</template>

<script>
import instance from "@/api/instance/javaserver";

export default {
  data() {
    return {
      form: {
        q: [],
        answer: "", // 答案，字符串形式
        id: "",
      },
      semester: "",
      description: "",
      questionTotal: "",
    };
  },
  created() {
    let id = this.$route.query.id;
    if (!id) {
      return;
    }
    this.form.id = id;
    // 获取答案
    instance.get("/paperAnswer/selectById/" + id).then((res) => {
      this.form.answer = res.data.answer; // ABC
      this.semester = res.data.semester;
      this.description = res.data.description;
      this.questionTotal = parseInt(res.data.questionTotal);
      if (!this.form.answer) {
        return;
      }
      for (let i = 0; i < this.form.answer.length; i++) {
        this.form.q[i + 1] = this.form.answer[i]; // {1: A, 2: B, 3: C}
      }
    });
    this.$message.warning("请一次过填写所有答案，以免答案错乱");
  },
  methods: {
    save() {
      this.$refs.formRef.validate((valid) => {
        if (valid) {
          this.form.answer = "";
          for (let i = 1; i < this.form.q.length; i++) {
            // {1: A, 2: B, 3: C} => ABC
            this.form.answer += this.form.q[i];
          }
          instance({
            url: "/paperAnswer/update",
            method: "PUT",
            data: this.form,
          }).then((res) => {
            if (res.status === 200) {
              // 表示成功保存
              this.$message.success("保存成功");
            } else {
              this.$message.error(res.message); // 弹出错误的信息
            }
          });
        }
      });
    },
    // 重置按钮
    reset() {
      this.form = {
        q: [],
        answer: "",
      };
    },
    cut() {
      for (let i = 0; i < this.form.answer.length; i++) {
        this.form.q[i + 1] = this.form.answer[i]; // {1: A, 2: B, 3: C}
      }
    },
  },
};
</script>

<style lang="scss" scoped></style>
