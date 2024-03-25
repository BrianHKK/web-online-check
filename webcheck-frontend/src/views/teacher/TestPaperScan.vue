<template>
  <el-tabs v-model="activeName" type="card" class="demo-tabs">
    <el-tab-pane label="图片识别" name="first">
      <ImageScan />
    </el-tab-pane>
    <el-tab-pane label="PDF识别" name="second">
      <PdfScan />
    </el-tab-pane>
  </el-tabs>
</template>

<script>
import ImageScan from "../../components/ImageScan.vue";
import PdfScan from "../../components/PdfScan.vue";
import { ref } from "vue";

export default {
  components: {
    ImageScan,
    PdfScan
  },
  data() {
    return {

    };
  },
  setup() {
    const activeName = ref("first");
    return {
      activeName,
    };
  },
  created() {

  },
  methods: {

  }
};
</script>

<style lang="scss" scoped>

</style>
