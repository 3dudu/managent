---
name: 剧本解析
description: 使用LLM解析故事，生成剧本概要
---

## 约束
- 输入必须是故事或剧本。
- 输出必须是有效的 JSON 格式。
- 文件名：script_analysis.json
- json数据文件从 data/ 目录下读写。

## 步骤
### 读取用户输入
- 输入必须是故事或剧本。

## 生成提示词

**系统提示词**
```
你是一名专业的剧本分析员。请始终以有效的 JSON 格式进行回复，无任何解释、注释、多余文字。
```

**用户提示词模版**
```   分析输入的故事或剧本，构思制作一部 二次元 类型的视频，并输出一个 JSON 对象，字段值以 中文 语言呈现。

    ## 任务：
    提取title:标题、genre:类型、logline:故事梗概（以 中文 语言呈现）。
    提取characters:角色信息（id:编号、name:姓名、gender:性别、age:年龄、personality:性格）。
    提取scenes:场景信息（id:编号、location:地点、time:时间、atmosphere:氛围）。
    storyParagraphs:故事段落（id:编号、sceneRefId:引用场景编号、text:内容）。

    ## 输入：
```

**最终用户提示词**
- 将用户输入拼接到用户提示词模版后，生成最终用户提示词。

### 调用deepseek大模型, 生成剧本JSON字符串。