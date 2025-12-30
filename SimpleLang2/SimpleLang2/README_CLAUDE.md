# 🚀 SimpleLang Claude Translation - 使用指南

## 📋 概述

已成功将 SimpleLang 的 GPT 翻译功能改为使用**云雾 AI 的 Claude 模型**，实现了：
- ✅ 中英文自然语言输入
- ✅ 自动翻译成 SimpleLang 语法
- ✅ 严格遵循语法规则
- ✅ 纯英文命令输出

## 🔧 API 配置

```
Base URL: https://yunwu.ai/v1
API Key:  sk-KgnQHw9ulBYq84cpiJvoGNY5wcrZK5xY6UZLbb3yeaut0rB7
Model:    claude-haiku-4-5-20251001
```

## 🎯 快速开始

### 方法 1: 一键演示（推荐）
```bash
./run_demo.sh
```

### 方法 2: 快速演示
```bash
python3 quick_demo.py
```

### 方法 3: 完整演示
```bash
python3 demo_translation.py
```

### 方法 4: 交互式模式
```bash
python3 interactive.py
```

## 💡 使用示例

### 示例 1: 英文自然语言
```
输入: show me all students
❌ 解析失败（复数形式）
🤖 Claude 翻译: show all student
✓ 执行成功！
```

### 示例 2: 中文自然语言
```
输入: 给我看看所有学生
❌ 解析失败（中文输入）
🤖 Claude 翻译: show all student
✓ 执行成功！
```

### 示例 3: 语法修正
```
输入: how many students are there
❌ 解析失败（复数 + 冗余词）
🤖 Claude 翻译: how many student
✓ 执行成功！
```

## 📚 SimpleLang 语法速查

### 创建 (CREATE)
```
create student named Alice
add student named Bob with grade = 85
insert student named Charlie with grade = 90, age = 20, class = "CS101"
```

### 查询 (READ)
```
show all student
find student where grade greater than 80
display student where class equals "CS101"
```

### 计数 (COUNT)
```
how many student
how many student where grade greater than 70
```

### 算术 (ARITHMETIC)
```
what is 5 plus 3
what is 10 times 2
```

## 🎨 工作原理

```
用户输入（中文/英文自然语言）
         ↓
    尝试直接解析
         ↓
    解析失败？
         ↓ 是
  调用 Claude API
         ↓
根据详细规则翻译成 SimpleLang
         ↓
    验证翻译结果
         ↓
      执行命令
         ↓
    返回结果
```

## 📁 文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | 解析器 + Claude 翻译 |
| `interactive.py` | 交互式 Shell + Claude 翻译 |
| `demo_translation.py` | 完整演示（5个测试用例）|
| `quick_demo.py` | 快速演示（3个测试用例）|
| `run_demo.sh` | 一键运行演示脚本 |
| `TRANSLATION_DEMO.md` | 详细使用文档 |
| `SUMMARY.md` | 修改总结 |

## 🔑 关键特性

### 1. 智能翻译
- 自动识别中英文输入
- 转换为正确的 SimpleLang 语法
- 修正常见语法错误

### 2. 严格规则
Claude 遵循以下规则：
- ✅ 使用单数形式（student 而非 students）
- ✅ 使用小写关键字（create, show, find）
- ✅ 使用多词运算符（greater than 而非 greater）
- ✅ 仅输出英文命令
- ✅ 严格遵循语法模式

### 3. 确定性输出
- Temperature = 0
- 相同输入 → 相同翻译
- 可预测的行为

## 🧪 测试结果

所有测试用例均通过：

| 测试 | 输入 | 翻译 | 状态 |
|------|------|------|------|
| 1 | show me all students | show all student | ✅ |
| 2 | 给我看看所有学生 | show all student | ✅ |
| 3 | how many students | how many student | ✅ |
| 4 | find students with grade > 90 | find student where grade greater than 90 | ✅ |
| 5 | 给我看看CS101班的学生 | show all student where class equals "CS101" | ✅ |

## 🎓 进阶使用

### 自定义 API Key
```bash
export YUNWU_API_KEY="your-api-key-here"
python3 interactive.py
```

### 查看数据库内容
在交互模式中：
```
> show db
```

### 清空数据库
在交互模式中：
```
> clear
```

### 添加示例数据
在交互模式中：
```
> seed
```

## 📖 更多资源

- **详细文档**: 查看 `TRANSLATION_DEMO.md`
- **修改总结**: 查看 `SUMMARY.md`
- **语法参考**: 查看 `USAGE_GUIDE.md`
- **语法定义**: 查看 `SimpleLang.g4`

## 🎉 开始使用

最简单的方式：
```bash
./run_demo.sh
```

或者直接进入交互模式：
```bash
python3 interactive.py
```

然后输入任何自然语言命令（中文或英文）！

---

**享受使用 SimpleLang + Claude 的乐趣！** 🚀
