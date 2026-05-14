
from agents import TopicAgent, ScriptAgent, StoryboardAgent, OptimizeAgent


class MultiAgentWorkflow:

    def __init__(self):
        self.topic_agent = TopicAgent()
        self.script_agent = ScriptAgent()
        self.storyboard_agent = StoryboardAgent()
        self.optimize_agent = OptimizeAgent()

    def run(self, keyword):

        topic = self.topic_agent.run(keyword)

        script = self.script_agent.run(topic)

        storyboard = self.storyboard_agent.run(script)

        optimize = self.optimize_agent.run(script)

        return {
            "topic": topic,
            "script": script,
            "storyboard": storyboard,
            "optimize": optimize
        }
