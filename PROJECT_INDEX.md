# 项目索引 — news

GitHub: https://github.com/jaojingomatic27-dev/news

## code/

| 文件 | 说明 |
|------|------|
| `daily_news_scanner.py` | 核心脚本：三源搜索 + 情感分析 + 中英翻译 + 简报邮件 |
| `setup_scheduled_task.ps1` | Windows 定时任务注册脚本 |
| `fetch_finanzen_news.py` | finanzen.net RSS 财经新闻抓取，生成德文摘要到 `data/` |
| `finanzen_workflow.json` | n8n 工作流：每日执行抓取脚本（n8n 已卸载，仅留档） |

## data/ (不提交)

| 文件 | 说明 |
|------|------|
| `news_YYYYMMDD.json` | 每日新闻原始数据（情感分析 + 翻译） |
| `translation_cache.json` | 英→中翻译缓存（持久化，避免重复翻译） |
| `report_YYYYMMDD_HHMM.html` | HTML 邮件报告快照 |
| `briefing_preview.html` | 最新简报预览 |
| `finanzen_news_YYYYMMDD_HHMM.txt` | finanzen.net 新闻抓取输出 |

## image/

> 暂无文件

## 根目录

| 文件 | 说明 |
|------|------|
| `account.txt` | Gmail 邮箱 + 应用专用密码（gitignore 排除） |
| `financial_products.txt` | 项目全部金融产品名录（来自 stock 项目） |
| `CLAUDE.md` | 项目专用规则 |
| `PROJECT_INDEX.md` | 本索引 |
| `PROJECT_LOG.md` | 项目操作日志 |
| `.gitignore` | 排除 account.txt / `__pycache__/` / `data/` |
