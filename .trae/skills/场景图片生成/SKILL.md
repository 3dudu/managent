---
name: 场景图片生成
description: 根据剧本分析中的场景信息，让LLM先生成场景绘图提示词，再将绘图提示词交给doubao doubao-seedream-4-5-251128 模型生成场景图片，需要将绘图提示词记录到场景json数据中
---

## 约束
- json数据文件从 data/ 目录下读取。
- 生成的图片存放在 assets/ 目录下。

## 用户提供APIKEY
用户需要提供豆包API密钥，用于调用豆包 seedream-4-5 模型生成图片。

## 调用LLM模型生成场景绘图提示词
### 功能说明
**系统提示词**
```
你是一名专业的影视美术设计师，擅长为影视场景设计环境、氛围、光影等，以专业词汇描述你设计的场景。
```
**用户提示词**
  ```
 为 ${genre} 类视频中的场景 生成高还原度图像提示词，图像风格必须为：${visualStyle}。
    场景 的描述信息如下: ${desc}
     - 场景要体现出地点、时间、氛围、环境、光影、色彩等，不要出现具体角色。
    只要输出场景的提示词，中文输出提示词，以逗号分隔，聚焦视觉细节（光线、质感、外观）。
```

  - 将用户提示词进行变量替换
  - 调用LLM模型生成场景绘图提示词
  - 记录场景绘图提示词到场景json数据中

## 场景图片生成脚本

### 功能说明
- 读取 `script_analysis.json` 中的场景数据和视觉提示词
- 调用豆包 seedream-4-5 模型生成场景图片
- 将生成的图片保存到 `scene_images` 目录
- 更新场景数据，添加图片路径信息

### 使用方法
1. 打开 `generate_scene_images.py` 文件，在 `API_KEY` 变量中填写你的豆包API密钥
2. 确保 `script_analysis.json` 文件已包含场景的视觉提示词
3. 运行脚本：`python3 generate_scene_images.py`

### 脚本位置
`/Users/zhujin/work/managent/.trae/skills/场景图片生成/generate_scene_images.py`
