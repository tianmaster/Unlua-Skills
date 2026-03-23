# UnLua Skills — AI 专用 UnLua 开发技能库

一套为 [UnLua](https://github.com/Tencent/UnLua.git) 项目量身打造的 AI Agent 技能库，帮助 AI 编码助手在 UnLua + UE5 开发中输出更稳定、更贴合项目实际的答案。

适配 GitHub Copilot、Claude Code、Cursor、Windsurf 及任何支持 [Agent Skills 规范](https://agentskills.io) 的 AI 工具。

---

## UnLua 简介

[UnLua](https://github.com/Tencent/UnLua.git) 是由腾讯开源的 Unreal Engine Lua 脚本插件，提供：

- **高性能 Lua 绑定** — 基于反射系统，零胶水代码即可在 Lua 中访问 UE 类型
- **Blueprint 替代 / 扩展** — 用 Lua 覆盖 Blueprint 事件，实现游戏逻辑热更新
- **C++ ↔ Lua 双向互调** — 支持从 C++ 调用 Lua 函数、从 Lua 调用 UFUNCTION
- **委托、容器、枚举全覆盖** — 原生支持 TArray、TMap、TSet、Delegate、MulticastDelegate
- **调试与热重载** — 支持 IDE 断点调试和运行时 Lua 代码热重载

UnLua 被广泛应用于国内外多款上线项目，是 UE + Lua 技术栈的主流选择。

---

## 为什么需要这套技能库？

直接向 AI 提问 UnLua 相关问题时，你通常会得到泛化的互联网答案。而这套技能库的价值在于：

- **固定项目约定** — 让 AI 优先使用你验证过的做法，而非猜测
- **决策驱动** — Skill 不是教程，而是可执行的规则 + 工作流
- **故障排查流程** — 内置 `symptom → locate → fix` 的结构化排障路径
- **分层组织** — 路由入口、规则、模式、案例、边界验证各司其职

---

## 可用技能

<!-- SKILLS:START -->
| 技能 | 说明 |
|------|------|
| [unlua-auto-assistant](skills/unlua-auto-assistant/) | 默认路由入口 — 将自然语言请求分发到最匹配的 UnLua 技能 |
| [unlua-project-context](skills/unlua-project-context/) | 项目结构与知识来源 — 目录布局、模块归属、source of truth |
| [unlua-binding](skills/unlua-binding/) | 绑定流程 — UnLuaInterface、GetModuleName、模块路径、生命周期入口 |
| [unlua-cpp-interop](skills/unlua-cpp-interop/) | Lua/C++ 互调 — Build.cs 依赖、API 锚点、桥接层设计 |
| [unlua-debugging](skills/unlua-debugging/) | 调试与排障 — 绑定失效、回调丢失、热重载、调试器连接 |
| [unlua-lua-patterns](skills/unlua-lua-patterns/) | Lua 高级模式 — 元表、弱表、协程、闭包、类继承、错误处理 |
<!-- SKILLS:END -->

---

## 技能之间的协作关系

技能之间相互引用、各有分工。`unlua-auto-assistant` 作为路由入口，将请求导向最合适的专项技能：

```
                      ┌─────────────────────────────┐
                      │    unlua-auto-assistant      │
                      │    （路由入口，请求分发）       │
                      └──────────────┬──────────────┘
                                     │
          ┌──────────┬───────────────┼───────────────┬──────────┐
          ▼          ▼               ▼               ▼          ▼
   ┌────────────┐ ┌───────────┐ ┌───────────┐ ┌──────────┐ ┌───────────┐
   │  project   │ │  binding  │ │cpp-interop│ │debugging │ │lua-patterns│
   │  context   │ │           │ │           │ │          │ │           │
   ├────────────┤ ├───────────┤ ├───────────┤ ├──────────┤ ├───────────┤
   │ 目录结构   │ │ 静态绑定  │ │ Lua→C++   │ │绑定失效  │ │ 元表/弱表 │
   │ 模块归属   │ │ 动态绑定  │ │ C++→Lua   │ │回调丢失  │ │ 协程/闭包 │
   │ 知识来源   │ │ 生命周期  │ │ Build.cs  │ │热重载    │ │ 类继承    │
   │ 文件定位   │ │ 模块路径  │ │ 桥接层    │ │调试器    │ │ 错误处理  │
   └────────────┘ └───────────┘ └───────────┘ └──────────┘ └───────────┘
```

---

## 目录结构

```text
Unlua-Skills/
  README.md                          ← 本文件
  skills/
    README.md                        ← 技能总览与编写规则
    scripts/
      validate_skills.py             ← 技能校验脚本
    unlua-auto-assistant/
      SKILL.md                       ← 路由入口技能
      agents/openai.yaml
      references/routing-rules.md
    unlua-project-context/
      SKILL.md                       ← 项目上下文技能
      agents/openai.yaml
      references/
    unlua-binding/
      SKILL.md                       ← 绑定流程技能
      agents/openai.yaml
      references/
    unlua-cpp-interop/
      SKILL.md                       ← Lua/C++ 互调技能
      agents/openai.yaml
      references/
    unlua-debugging/
      SKILL.md                       ← 调试排障技能
      agents/openai.yaml
      references/
    unlua-lua-patterns/
      SKILL.md                       ← Lua 高级模式技能
      agents/openai.yaml
      references/
```

每个技能目录遵循统一结构：

| 文件 | 作用 |
|------|------|
| `SKILL.md` | 短小、可路由、可执行的核心规则和工作流 |
| `agents/openai.yaml` | 提升 AI 发现和调用准确性的元信息 |
| `references/*.md` | 详细索引、模式清单、案例库 |

---

## 安装方式

### 方式一：CLI 安装（推荐）

```bash
# 安装所有技能
npx skills add tianmaster/Unlua-Skills

# 安装指定技能
npx skills add tianmaster/Unlua-Skills --skill unlua-binding unlua-debugging

# 列出可用技能
npx skills add tianmaster/Unlua-Skills --list
```

### 方式二：克隆并复制

```bash
git clone https://github.com/tianmaster/Unlua-Skills.git
cp -r Unlua-Skills/skills/* .agents/skills/
```

### 方式三：Git Submodule

```bash
git submodule add https://github.com/tianmaster/Unlua-Skills.git .agents/unlua-skills
```

### 方式四：Fork 后自定义

1. Fork 本仓库
2. 按你的项目约定修改技能内容
3. 将你的 Fork 引入到项目中

---

## 使用示例

安装完成后，直接向你的 AI 助手提问即可自动匹配技能：

```
"我的 Actor 绑定了 Lua 但没有执行生命周期函数"
→ 使用 unlua-binding + unlua-debugging

"C++ 怎么调用 Lua 里的函数"
→ 使用 unlua-cpp-interop

"GetModuleName 应该返回什么"
→ 使用 unlua-binding

"这个逻辑应该放在哪个目录"
→ 使用 unlua-project-context

"热重载后某些回调失效了"
→ 使用 unlua-debugging

"怎么用元表实现继承"
→ 使用 unlua-lua-patterns
```

---

## 校验

运行校验脚本，确保所有技能文件结构完整：

```powershell
python skills/scripts/validate_skills.py
```

预期输出：

```text
Validation OK
```

---

## 设计原则

- **Skill 是决策库，不是教程库** — 只写规则、工作流和故障处理
- **SKILL.md 保持短小** — 大段内容放到 `references/`
- **优先使用真实项目代码作为来源** — 而非泛化互联网知识
- **自动化校验** — 脚本保证结构一致性和内容质量

---

## 后续规划

- [ ] 新增 `unlua-containers-delegates` — 容器与委托操作
- [ ] 新增 `unlua-networking-hotreload` — 网络同步与热重载
- [ ] 补充 tutorial 索引和测试覆盖索引的自动生成脚本
- [ ] 从真实业务项目中提取更多 `references/` 模式

---

## 贡献

欢迎提交 PR 和 Issue！

### 贡献须知

- `name` 必须与目录名完全一致（小写、连字符分隔）
- `description` 要包含高频触发短语以提升 AI 发现精度
- `SKILL.md` 控制在 500 行以内，细节放到 `references/`
- 参考内容应可回溯到 UnLua 源码或项目真实用法

---

## 许可证

[MIT](LICENSE)
