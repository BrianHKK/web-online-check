import { createRouter, createWebHashHistory } from "vue-router";
// import HomeView from "../views/HomeView.vue";

// import Vue from 'vue'
// import Router from 'vue-router'
// import All from '@/components/All.vue'
// import Main from '@/components/Main.vue'

/* 懒加载方式，当路由被访问的时候才加载对应的组件 */

const WebLogin = () => import("@/views/login/index.vue");
const WebRegister = () => import("@/views/RegisterPage.vue");
const WebLayout = () => import("@/components/WebLayout.vue");
const StudentPanel = () => import("@/views/student/StudentPanel.vue");
const TeacherPanel = () => import("@/views/teacher/TeacherPanel.vue");

const ScoreList = () => import("@/views/teacher/ScoreList.vue");
const JudgeTable = () => import("@/views/teacher/JudgeTable.vue");
const QuestionSetting = () => import("@/views/teacher/QuestionSetting.vue");
const ImgSetting = () => import("@/views/teacher/ImgSetting.vue");
const CodeSetting = () => import("@/views/teacher/CodeSetting.vue");

// 学生组件
const StudentAnswer = () => import("@/views/student/StudentAnswer");
const QuestionList = () => import("@/views/student/QuestionList");
const ImgList = () => import("@/views/student/ImgList");

// 通用组件
const AnswerRequire = () => import("@/components/AnswerRequire");

const Test = () => import("@/views/TestPage.vue");

const routes = [
  {
    path: "/",
    name: "WebLayout",
    component: WebLayout,
    redirect: "stu",
    children: [
      {
        path: "/stu",
        name: "Student",
        component: StudentPanel,
        redirect: "/stu/list",
        children: [
          {
            path: "answer",
            name: "StudentAnswer",
            component: StudentAnswer,
          },
          {
            path: "list",
            name: "QuestionList",
            component: QuestionList,
          },
          {
            path: "imgs",
            name: "ImgList",
            component: ImgList,
          },
          {
            path: "require",
            name: "SAnswerRequire",
            component: AnswerRequire
          },
          {
            path: "task",
            name: "BigTaskStudent",
            component: () => import("../views/student/BigTaskStudent.vue"),
          }
        ],
      },
      {
        path: "/login",
        name: "Login",
        component: WebLogin,
      },
      {
        path: "/register",
        name: "Register",
        component: WebRegister,
      },
      {
        path: "/teacher",
        name: "Teacher",
        component: TeacherPanel,
        redirect: "/teacher/home",
        children: [
          {
            path: "list",
            name: "ScoreList",
            component: ScoreList,
          },
          {
            path: "home",
            name: "JudgeTable",
            component: JudgeTable,
          },
          {
            path: "setting",
            name: "QuestionSetting",
            component: QuestionSetting,
          },
          {
            path: "img-setting",
            name: "ImgSetting",
            component: ImgSetting,
          },
          {
            path: "code-setting",
            name: "CodeSetting",
            component: CodeSetting,
          },
          {
            path: "require",
            name: "TAnswerRequire",
            component: AnswerRequire,
          },
          {
            path: "quiz-setting",
            name: "QuizSetting",
            component: () => import("../views/teacher/QuizSetting.vue"),
          },
          {
            path: "tag-setting",
            name: "TagSetting",
            component: () => import("../views/teacher/TagSetting.vue"),
          },
          {
            path: "function-setting",
            name: "FunctionSetting",
            component: () => import("../views/teacher/FunctionSetting.vue"),
          },
          {
            path: "user-setting",
            name: "UserSetting",
            component: () => import("../views/teacher/UserSetting.vue"),
          },
          {
            path: "task",
            name: "BigTaskTeacher",
            component: () => import("../views/teacher/BigTaskTeacher.vue"),
          },
          {
            path: "taskDetail",
            name: "TaskDetail",
            component: () => import("../views/teacher/TaskDetail.vue"),
          },
          {
            path: "paper",
            name: "TestPaperTeacher",
            component: () => import("../views/teacher/TestPaperTeacher.vue"),
          },
          {
            path: "scan",
            name: "TestPaperScan",
            component: () => import("../views/teacher/TestPaperScan.vue"),
          },
          {
            path: "paperAnswer",
            name: "TestPaperAnswer",
            component: () => import("../views/teacher/TestPaperAnswer.vue"),
          },
          {
            path: "paperAnswerSetting",
            name: "TestPaperAnswerSetting",
            component: () => import("../views/teacher/TestPaperAnswerSetting.vue"),
          },
        ],
      },
      {
        path: "/test",
        name: "test",
        component: Test,
      },
      {
        path: "/403",
        name: "NotAccessPage",
        meta: { name: '无权访问' },
        component: () => import("../views/NotAccessPage.vue"),
      },
    ],
  },
  {
    path: "/:catchAll(.*)",
    redirect: '/404',
  },
  // {
  //   path: "/template",
  //   name: "tempalte",
  //   component: TemplateHtml,
  // },
];

const router = createRouter({
  history: createWebHashHistory(),
  // history: createWebHistory(),
  base: "/webcheck/",
  routes,
});

router.beforeEach((to, from, next) => {
  let adminPaths = ["/teacher"];
  let userType = JSON.parse(localStorage.getItem("user-type") || "{}");

  if (userType !== 1 && adminPaths.includes(to.path)) {
    // 如果当前登录的用户不是管理员，然后当前的到达的路径是管理员才有权限访问的路径，那这个时候我就让用户去到一个没有权限的页面，不让他访问实际的页面
    next("/403");
  } else {
    next();
  }
});

export default router;
