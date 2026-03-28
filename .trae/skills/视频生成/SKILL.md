---
name: 视频生成
version: 1.0.0
description: 调用豆包视频模型 Seedance 1.0 lite i2v 生成视频，将角色图和场景图作为参考图
---

## 功能说明

### 1. 分镜解析与提示词生成
- 读取 `storyboard_scene_1.json` 分镜数据
- 解析每个分镜的 `shotSize`、`cameraMovement`、`actionSummary`、`keyframes` 等信息
- 调用 LLM 生成视频生成提示词
- 提示词生成后需用户确认，同意继续下一步生成视频，不同意则重新生成提示词

### 2. 视频生成
- 从分镜中获取角色和场景信息
- 提取角色和场景图片作为 i2v 模型的参考图
- 结合生成的视频提示词，调用豆包视频模型 Seedance 1.0 lite i2v 生成视频
- 生成完成后需用户确认是否继续下一个分镜或结束生成

## 技术参数

### 模型信息
- 模型名称：Seedance 1.0 lite i2v
- API 端点：https://ark.cn-beijing.volces.com/api/v3/videos/generations

### 视频参数
- 分辨率：1080p
- 帧率：24fps
- 格式：MP4
- 最长时长：60秒

## 使用方法

### 1. 准备工作
- 确保已完成剧本解析、分镜制作、角色图片生成和场景图片生成
- 确保 `storyboard_scene_1.json` 文件存在且包含完整的分镜数据
- 确保角色和场景图片已生成并保存在相应目录

### 2. 配置
- 打开 `generate_video.py` 文件，在 `API_KEY` 变量中填写你的豆包API密钥

### 3. 运行
- 运行脚本：`python3 generate_video.py`
- 按照提示进行操作：
  1. 查看生成的视频提示词并确认
  2. 等待视频生成完成
  3. 确认是否继续生成下一个分镜

## 脚本位置

`/Users/zhujin/work/managent/.trae/skills/视频生成/generate_video.py`
