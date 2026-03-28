#!/usr/bin/env python3
# 作者：朱晋
# 创建时间：2026-03-28
# TASK-ID: generate-storyboards

import json
import os

# 配置
SCRIPT_FILE = "data/script_analysis.json"
OUTPUT_DIR = "data"

# 确保输出目录存在
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_script_data():
    """加载剧本分析数据"""
    try:
        with open(SCRIPT_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"错误：未找到文件 {SCRIPT_FILE}")
        return None

def generate_storyboard_for_scene(scene, scene_paragraphs, script_data):
    """为单个场景生成分镜脚本"""
    scene_id = scene.get("id", "")
    location = scene.get("location", "")
    time = scene.get("time", "")
    atmosphere = scene.get("atmosphere", "")
    
    # 拼接场景故事段落
    paragraphs = ""
    for para in scene_paragraphs:
        paragraphs += para.get("text", "") + "\n"
    
    # 提取角色信息
    characters = []
    for char in script_data.get("characters", []):
        characters.append({
            "name": char.get("name", ""),
            "gender": char.get("gender", ""),
            "age": char.get("age", ""),
            "personality": char.get("personality", "")
        })
    
    # 生成分镜脚本（这里简化处理，实际可以调用LLM生成）
    storyboard = []
    
    # 示例：生成3个镜头
    shot1 = {
        "id": "1",
        "sceneId": scene_id,
        "actionSummary": f"镜头从远处的{location}开始，逐渐向场景中心推进，展示{atmosphere}的氛围",
        "cameraMovement": "前推",
        "shotSize": "全景",
        "characters": [char.get("name") for char in characters],
        "keyframes": [
            {
                "id": "1-1",
                "type": "start",
                "visualPrompt": f"{time}的{location}，{atmosphere}，远处的环境细节"
            },
            {
                "id": "1-2",
                "type": "end",
                "visualPrompt": f"{time}的{location}，{atmosphere}，场景中心的细节"
            }
        ],
        "interval": {
            "id": "1-1",
            "startKeyframeId": "1-1",
            "endKeyframeId": "1-2",
            "duration": 8,
            "motionStrength": 70,
            "status": "pending"
        }
    }
    
    shot2 = {
        "id": "2",
        "sceneId": scene_id,
        "actionSummary": "主要角色在场景中的动作和对话",
        "cameraMovement": "固定",
        "shotSize": "中景",
        "characters": [char.get("name") for char in characters],
        "keyframes": [
            {
                "id": "2-1",
                "type": "start",
                "visualPrompt": f"{characters[0].get('name')}在{location}中的动作，{atmosphere}"
            },
            {
                "id": "2-2",
                "type": "end",
                "visualPrompt": f"{characters[0].get('name')}在{location}中的表情，{atmosphere}"
            }
        ],
        "interval": {
            "id": "2-1",
            "startKeyframeId": "2-1",
            "endKeyframeId": "2-2",
            "duration": 6,
            "motionStrength": 30,
            "status": "pending"
        }
    }
    
    shot3 = {
        "id": "3",
        "sceneId": scene_id,
        "actionSummary": f"镜头从角色面部特写慢慢拉远，展示整个{location}的场景",
        "cameraMovement": "后拉",
        "shotSize": "全景",
        "characters": [char.get("name") for char in characters],
        "keyframes": [
            {
                "id": "3-1",
                "type": "start",
                "visualPrompt": f"{characters[0].get('name')}的面部特写，{atmosphere}"
            },
            {
                "id": "3-2",
                "type": "end",
                "visualPrompt": f"整个{location}的场景，{atmosphere}，角色在场景中的位置"
            }
        ],
        "interval": {
            "id": "3-1",
            "startKeyframeId": "3-1",
            "endKeyframeId": "3-2",
            "duration": 8,
            "motionStrength": 60,
            "status": "pending"
        }
    }
    
    storyboard.extend([shot1, shot2, shot3])
    return storyboard

def main():
    """主函数"""
    script_data = load_script_data()
    if not script_data:
        return
    
    scenes = script_data.get("scenes", [])
    story_paragraphs = script_data.get("storyParagraphs", [])
    
    if not scenes:
        print("错误：剧本分析数据中没有场景信息")
        return
    
    print(f"开始生成分镜脚本，共 {len(scenes)} 个场景")
    
    for scene in scenes:
        scene_id = scene.get("id", "")
        location = scene.get("location", "")
        
        print(f"\n处理场景 {scene_id}: {location}")
        
        # 提取当前场景的故事段落
        scene_paragraphs = [para for para in story_paragraphs if para.get("sceneRefId") == scene_id]
        
        # 生成分镜脚本
        storyboard = generate_storyboard_for_scene(scene, scene_paragraphs, script_data)
        
        # 保存分镜脚本
        output_file = os.path.join(OUTPUT_DIR, f"storyboard_scene_{scene_id}.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(storyboard, f, ensure_ascii=False, indent=2)
        
        print(f"分镜脚本已保存到: {output_file}")
    
    print("\n所有场景的分镜脚本生成完成！")

if __name__ == "__main__":
    main()
