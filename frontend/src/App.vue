<template>
  <div class="app-shell">
    <aside class="app-side">
      <h1 class="app-title">智能翻译质量评估与校对系统</h1>
      <nav class="nav-list">
        <RouterLink v-for="item in navItems" :key="item.path" :to="item.path" class="nav-item">
          {{ item.label }}
        </RouterLink>
      </nav>
    </aside>
    <main class="app-main">
      <header class="app-head">
        <span class="head-desc">对机器翻译结果进行自动质量评估和校对，审校标注翻译质量等级和错误类型，训练评估模型后自动评分并标注修改建议，经高级审校复核后持续提升翻译质量。</span>
      </header>
      <RouterView :key="$route.path" />
    </main>
  </div>
</template>

<script setup lang="ts">
const navItems = [{ label: "运营概览", path: "/" }, { label: "翻译项目", path: "/translation_project" }, { label: "原文管理", path: "/source_manager" }, { label: "错误类型", path: "/error_type" }, { label: "质量标准", path: "/quality_standard" }, { label: "标注项目", path: "/annotation_project" }, { label: "标注审核", path: "/annotation_audit" }, { label: "评估语料", path: "/eval_corpus" }, { label: "模型注册", path: "/model_registry" }, { label: "训练执行", path: "/training_runner" }, { label: "模型评估", path: "/eval_benchmark" }, { label: "质量评估", path: "/qa_service" }, { label: "高级审校", path: "/senior_review" }, { label: "改进反馈", path: "/improvement_feedback" }, { label: "术语库", path: "/term_glossary" }, { label: "项目报告", path: "/project_report" }, { label: "监控看板", path: "/monitor_dashboard" }, { label: "通知中心", path: "/notify_center" }, { label: "数据导出", path: "/data_export" }, { label: "归档服务", path: "/archive_service" }, { label: "系统配置", path: "/system_config" }]
</script>
