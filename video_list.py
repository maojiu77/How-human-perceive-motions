import os
import json

# 文件夹路径（相对于当前目录）
folders = ['animal', 'human', '3d']

# 每类视频的命名规则（用于打标签）
human_labels = {
    'Archery': 'Human-Archery',
    'BabyCrawling': 'Human-BabyCrawling',
    'BalanceBeam': 'Human-BalanceBeam',
    'BandMarching': 'Human-BandMarching',
    'BaseballPitch': 'Human-BaseballPitch',
    'BasketballDunk': 'Human-BasketballDunk',
    'Basketball': 'Human-Basketball',
    'BenchPress': 'Human-BenchPress',
    'Bike': 'Human-Bike',
    'Billiards': 'Human-Billiards',
    'BlowDryHair': 'Human-BlowDryHair',
    'BodyWeightSquats': 'Human-BodyWeightSquats',
    'Bowling': 'Human-Bowling',
    'BoxingPunchingBag': 'Human-BoxingPunchingBag',
    'BoxingSpeedBag': 'Human-BoxingSpeedBag',
    'BreastStroke': 'Human-BreastStroke',
    'BrushingTeeth': 'Human-BrushingTeeth',
    'CleanAndJerk': 'Human-CleanAndJerk',
    'CliffDiving': 'Human-CliffDiving',
    'Diving': 'Human-Diving',
    'Fencing': 'Human-Fencing',
    'FloorGymnastics': 'Human-FloorGymnastics',
    'HorseRiding': 'Human-HorseRiding',
    'JumpingJack': 'Human-JumpingJack',
    'JumpRope': 'Human-JumpRope',
    'Shotput': 'Human-Shotput',
    'SoccerJuggling': 'Human-SoccerJuggling',
    'TaiChi': 'Human-TaiChi',
    'TennisSwing': 'Human-TennisSwing',
    'Typing': 'Human-Typing',
    'WalkingWithDog': 'Human-WalkingWithDog',
    'Walking': 'Human-Walking'

}

animal_labels = {
    'Bird': 'Animal-Bird',
    'Bear': 'Animal-Camel',
    'Cat': 'Animal-Cat',
    'Camel': 'Animal-Camel',
    'buzhidao': 'Animal-Other',
    'Crocodile1': 'Animal-Crocodile1',
    'Dog': 'Animal-Dog',
    'Dear': 'Animal-Dear',
    'Duck': 'Animal-Duck',
    'Elephant': 'Animal-Elephant',
    'Fish': 'Animal-Fish',
    'Fox': 'Animal-Fox',
    'Frog': 'Animal-Frog',
    'Giraffe': 'Animal-Giraffe',
    'Goat': 'Animal-Goat',
    'Horse': 'Animal-Horse',
    'Jellyfish': 'Animal-Jellyfish',
    'Leopard': 'Animal-Leopard',
    'Monkey': 'Animal-Monkey',
    'Ostrich': 'Animal-Ostrich',
    'Pig': 'Animal-Pig',
    'Rat': 'Animal-Rat',
    'Rhino': 'Animal-Rhino',
    'Sea turtle': 'Animal-SeaTurtle',
    'Shark': 'Animal-Shark',
    'Snake': 'Animal-Snake',
    'Tiger': 'Animal-Tiger',
    'Turtle': 'Animal-Turtle',
    'Wolf': 'Animal-Wolf',
    'Zebra': 'Animal-Zebra'

}

motion_labels = {
    'Orientation-based': ('Orientation', 'Orientation'),
    'Path-based': ('Path', 'Path'),
    'Rotate-Around': ('Rotate', 'Around'),
    'Rotate-Down Up': ('Rotate', 'DownUp'),
    'Rotate-Left Right': ('Rotate', 'LeftRight'),
    'Rotate-Right Left': ('Rotate', 'RightLeft'),
    'Rotate-Up Down': ('Rotate', 'UpDown'),
    'Scaling-zoomin': ('Scaling', 'ZoomIn'),
    'Scaling-zoomout': ('Scaling', 'ZoomOut'),
    'Translation-Behind Front': ('Translate', 'BehindFront'),
    'Translation-Bottom Top': ('Translate', 'BottomTop'),
    'Translation-Front Behind': ('Translate', 'FrontBehind'),
    'Translation-Left Right': ('Translate', 'LeftRight'),
    'Translation-Right Left': ('Translate', 'RightLeft'),
    'Translation-Top Bottom': ('Translate', 'TopBottom')
}

video_entries = []


for folder in folders:
    for filename in os.listdir(folder):
        if not (filename.endswith('.mp4') or filename.endswith('.avi')):
            continue

        filepath = f"{folder}/{filename}"
        true_label = None
        entry = {'file': filepath}  # 先初始化基本信息

        if folder == 'animal':
            for prefix, label in animal_labels.items():
                if filename.lower().startswith(prefix.lower().replace(" ", "")):
                    true_label = label
                    break
            if not true_label:
                true_label = 'Animal-Other'

            entry['true_label'] = true_label

        elif folder == 'human':
            for prefix, label in human_labels.items():
                if filename.lower().startswith(prefix.lower()):
                    true_label = label
                    break
            if not true_label:
                true_label = 'Human-Other'

            entry['true_label'] = true_label

        elif folder == '3d':
            base_name = filename.split('.')[0]
            true_label = '3D-Other'
            mid_class = 'Other'
            sub_class = 'Other'
            for key, (mid, sub) in motion_labels.items():
                if key in base_name:
                    true_label = f"3D-{mid}-{sub}"
                    mid_class = mid
                    sub_class = sub
                    break

            entry['true_label'] = true_label
            entry['true_main'] = '3D'
            entry['mid_class'] = mid_class
            entry['sub_class'] = sub_class

        video_entries.append(entry)

# 添加视频编号
for idx, video in enumerate(video_entries, start=1):
    video['video_id'] = f"{idx:03d}"

# 保存 JSON 文件
with open('video_list.json', 'w', encoding='utf-8') as f:
    json.dump(video_entries, f, indent=2, ensure_ascii=False)

print(f"✅ 已生成 video_list.json，共 {len(video_entries)} 个视频。")