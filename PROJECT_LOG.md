# 项目日志 — news

## [2026-12-22 19:22] 项目迁移后路径更新

- **输入命令**: "把所有知识库相关内容整合到一个项目 项目文件夹C:\AI\knowledge-base 其他地方存的文件和文件夹都删除 GitHub上同样"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. 随 knowledge-base 根目录从 `C:\AI\cc` 迁至 `C:\AI\knowledge-base`
  2. `daily_news_scanner.py` 的 PROJECT_ROOT、CLAUDE.md、financial_products.txt 中的路径已更新
  3. GitHub 远端仓库保持不变（jaojingomatic27-dev/news）
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `code/daily_news_scanner.py` | PROJECT_ROOT 改为 `C:\AI\knowledge-base\news` |
  | `CLAUDE.md`、`financial_products.txt` | 路径引用更新 |
  | `PROJECT_LOG.md` | 本条目 |

## [2026-12-07 19:40] 归档 finanzen.net 财经新闻抓取工具

- **输入命令**: "C:\AI 这个文件夹里的文件 finanzen_workflow.json finanzen_news_.txt 和fetch_finanzen_news.py 是做什么用的 把它们放到相应的项目文件夹中"
- **PROJECT_INDEX 变更**: `code/` 新增 `fetch_finanzen_news.py`、`finanzen_workflow.json`；`data/` 新增 `finanzen_news_*.txt`
- **关键发现**:
  1. 三个文件原位于 `C:\AI`，属于 finanzen.net RSS 财经新闻抓取工具
  2. `fetch_finanzen_news.py` 原硬编码输出到 `C:\AI`，已改为输出到项目 `data/` 目录
  3. 时间获取改为 `datetime.now().astimezone()`，遵循德国本地时间规则
  4. n8n 工作流已随 Docker 卸载而失效，工作流文件仅作配置留档
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `code/fetch_finanzen_news.py` | 从 `C:\AI` 移入；输出路径改为 `data/`，时间改用本地时区 |
  | `code/finanzen_workflow.json` | 从 `C:\AI` 移入；cwd 更新为新脚本目录 |
  | `data/finanzen_news_.txt` | 空文件，移入 `data/`（gitignore 不提交） |
  | `PROJECT_INDEX.md` | 新增上述文件条目 |
  | `PROJECT_LOG.md` | 本条目 |

## [2026-06-05 02:28] VIX 恐慌指数集成

- **输入命令**: "在邮件开头加上恐慌指数 并说明 当时恐慌指数在什么位置"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. VIX 通过 yfinance `^VIX` 获取，与现有数据源一致
  2. 恐慌指数分 6 档：极度平静 (≤12) / 正常偏低 (12-20) / 中等波动 (20-25) / 高波动 (25-30) / 恐慌 (30-40) / 极度恐慌 (>40)
  3. 变更方向用颜色区分：VIX ↓ 绿色（利多）、VIX ↑ 红色（利空）
  4. 展示当前值、变动、百分比、区间标签和解读文字
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `code/daily_news_scanner.py` | 新增 fetch_vix / vix_interpretation / render_vix_html；修改 generate_html_report 签名和 HTML 模板；main() 中加 VIX 获取步骤 |

## [2026-06-05 00:10] 独立 GitHub 仓库 + 项目索引/日志更新

- **输入命令**: "不是应该新建news库 然后同步吗 改过来" + "更新项目索引 和项目日志"
- **PROJECT_INDEX 变更**: 新增 `translation_cache.json`、`briefing_preview.html`；data/ 标注为不提交
- **关键发现**:
  1. news 项目从 knowledge-base 仓库独立，创建 https://github.com/jaojingomatic27-dev/news
  2. 三个仓库统一中英文简介格式
  3. `.gitignore` 扩展为排除 `account.txt`、`__pycache__/`、`data/`
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `.gitignore` | 扩展排除规则 |
  | `PROJECT_INDEX.md` | 新增 translation_cache 等条目 |
  | `PROJECT_LOG.md` | 补充遗漏日志 |

## [2026-06-05 00:00] 天气 + 德国时间 + 路透社 + 高亮修复

- **输入命令**: "在开头加上德国时间和北京德国法兰克福和杜塞尔多夫的天气" + "avgo就是博通 Elon Musk是人名 公司名Palantir没认出来" + "整体中性高亮显示 能不能把路透社加到信息源"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. 德国天气：wttr.in 免费 API，法兰克福 + 杜塞尔多夫双城
  2. 天气翻译：35 种天气状况英→中映射表
  3. 心灵鸡汤：根据天气代码 + 温度分 6 档（晴热/晴凉/雨/云/热/冷）
  4. 路透社数据源：`site:reuters.com` Google News 搜索，每标的 +0~9 条，总新闻量 250→358
  5. 整体判断高亮：颜色圆角标签（绿/橙/红）
  6. 公司名修复：添加 AVGO/PLTR ticker 映射，移除 Elon Musk/Jensen Huang 人名
  7. 中文 Palantir 音译：5 种变体覆盖（帕兰提尔/蒂尔/泰尔/帕拉提尔/蒂尔）
  8. 时间格式统一：去掉 CEST/EDT 后缀，改为"德国时间/美东时间"
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `code/daily_news_scanner.py` | 新增 fetch_reuters_news / weather / soup / 修复高亮 |

## [2026-06-04 23:35] 简报风格 + 中英双语 + 公司名高亮

- **输入命令**: "格式很好保留 不用把新闻列出来 你看邮新闻 总结然后只给我看简报" + "新闻翻译成中文 英文原文跟在后面 每个新闻提到的公司 公司名字高亮"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. 邮件改为简报风格：不再逐条罗列新闻，改为每个组合一张卡片（信号+标签+最多3条关键标题）
  2. 中英双语标题：中文翻译在前（深色粗体），英文原文在后（灰色小字），用 `deep-translator` (Google Translate) 实现
  3. 公司名高亮：中英文均支持（如 博通→红色、英伟达→绿色、特斯拉→红色），用 `<span>` 着色
  4. 翻译缓存持久化到 `data/translation_cache.json`，首次 246 条全翻译，后续仅翻译新增标题
  5. 限速策略：每 5 条暂停 0.5 秒，避免触发 Google 反爬
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `code/daily_news_scanner.py` | 新增翻译+高亮+简报重构 |

## [2026-06-04 23:15] SMTP 认证打通 + 首封邮件发送成功

- **输入命令**: "Google 应用专用密码 lpks qytc xmqd hikj"
- **PROJECT_INDEX 变更**: 无
- **关键发现**:
  1. Google 要求应用专用密码（16 位），普通密码在 SMTP/IMAP 上均被拒绝
  2. 首封正式报告邮件成功发送到 jaojingomatic27@googlemail.com
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `account.txt` | 更新为 16 位应用专用密码 |

## [2026-06-04 23:00] 每日盘前新闻扫描系统初始化

- **输入命令**: "每天美股开盘前一个小时 搜索全网过去24小时关于这些公司的会影响股价的新闻，给出评价 是利多还是利空"
- **PROJECT_INDEX 变更**: 新建项目，创建完整文件结构
- **关键发现**:
  1. 覆盖 8 只标的（铁三角 NVDA/MSFT/ORCL + 窜天猴 PLTR/SMCI/TSLA + DCA SPY/AVGO）
  2. 三数据源：yfinance + Google News RSS + Reuters，去重后约 350 条/天
  3. 自定义金融情感词典：50+ 利多/利空正则模式，含修饰词加权（amplifier ×1.3 / diminisher ×0.7）
  4. 邮件通过 Gmail SMTP 发送 HTML 暗色主题简报
  5. Windows 定时任务：每日 20:30（德国时间 14:30 CEST），周一至周五
- **生成/修改的文件**:
  | 文件 | 说明 |
  |------|------|
  | `CLAUDE.md` | 项目专用规则 |
  | `PROJECT_INDEX.md` | 项目文件索引 |
  | `PROJECT_LOG.md` | 本日志 |
  | `code/daily_news_scanner.py` | 核心脚本 |
  | `code/setup_scheduled_task.ps1` | Windows 定时任务注册脚本 |
