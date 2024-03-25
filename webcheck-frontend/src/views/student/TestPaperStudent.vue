<template>
  <el-row class="question-list">
    <el-upload
    ref="upload"
    class="upload-demo"
    action="https://run.mocky.io/v3/9d059bf9-4660-45f2-925d-ce80ad6c4d15"
    :limit="1"
    :on-exceed="handleExceed"
    :auto-upload="false"
    list-type="picture"
  >
    <template #trigger>
      <el-button type="primary">选择图片</el-button>
    </template>
    <el-button class="ml-3" type="success" @click="submitUpload">
      开始识别
    </el-button>
    <template #tip>
      <div class="el-upload__tip text-red">
        limit 1 file, new file will cover the old file
      </div>
    </template>
  </el-upload>
  </el-row>
</template>

<script setup>
import { ref } from 'vue'
import { genFileId } from 'element-plus'

const upload = ref(null)

const handleExceed = (files) => {
  upload.value.clearFiles()
  const file = files[0]
  file.uid = genFileId()
  upload.value.handleStart(file)
}

const submitUpload = () => {
  upload.value.submit()
}
</script>

<style lang="scss" scoped>

</style>
