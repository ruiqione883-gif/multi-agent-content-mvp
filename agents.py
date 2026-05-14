
class TopicAgent:
    def run(self, keyword):
        return f"围绕『{keyword}』生成热点内容方向：行业趋势、用户痛点、购买决策。"


class ScriptAgent:
    def run(self, topic):
        return f'''
【短视频脚本】

开场：
你知道为什么越来越多人关注{topic}吗？

中段：
今天用3分钟告诉你核心原因。

结尾：
关注我，持续获取更多行业洞察。
'''


class StoryboardAgent:
    def run(self, script):
        return [
            "镜头1：人物出场 + 快速特写",
            "镜头2：数据展示 + 转场",
            "镜头3：产品展示 + 配音",
            "镜头4：结尾 CTA"
        ]


class OptimizeAgent:
    def run(self, script):
        return {
            "title": "爆款标题：99%的人还不知道的行业变化",
            "cover_text": "行业风口来了",
            "hashtags": ["#AI", "#短视频", "#内容运营"]
        }
