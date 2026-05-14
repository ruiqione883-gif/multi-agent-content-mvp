
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from workflow import MultiAgentWorkflow

app = FastAPI()

workflow = MultiAgentWorkflow()


HTML_PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Multi-Agent MVP</title>
    <style>
        body {
            font-family: Arial;
            max-width: 900px;
            margin: 40px auto;
        }
        textarea {
            width: 100%;
            height: 120px;
        }
        .card {
            border: 1px solid #ddd;
            padding: 16px;
            margin-top: 20px;
            border-radius: 12px;
        }
        button {
            padding: 12px 20px;
            cursor: pointer;
        }
    </style>
</head>
<body>

<h1>多 Agent 内容生产系统</h1>

<form method="post" action="/generate">
    <input type="text" name="topic" placeholder="输入行业或关键词" style="width:100%;padding:12px;" />
    <br><br>
    <button type="submit">生成内容</button>
</form>

</body>
</html>
'''


@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML_PAGE


@app.post("/generate", response_class=HTMLResponse)
async def generate(topic: str = Form(...)):

    result = workflow.run(topic)

    html = f'''
    <html>
    <body style="font-family:Arial;max-width:1000px;margin:40px auto;">

    <h1>生成结果</h1>

    <div style="border:1px solid #ddd;padding:20px;border-radius:12px;margin-top:20px;">
        <h2>选题 Agent</h2>
        <p>{result["topic"]}</p>
    </div>

    <div style="border:1px solid #ddd;padding:20px;border-radius:12px;margin-top:20px;">
        <h2>脚本 Agent</h2>
        <pre>{result["script"]}</pre>
    </div>

    <div style="border:1px solid #ddd;padding:20px;border-radius:12px;margin-top:20px;">
        <h2>分镜 Agent</h2>
        <ul>
            {''.join([f"<li>{x}</li>" for x in result["storyboard"]])}
        </ul>
    </div>

    <div style="border:1px solid #ddd;padding:20px;border-radius:12px;margin-top:20px;">
        <h2>优化 Agent</h2>
        <p>标题：{result["optimize"]["title"]}</p>
        <p>封面文案：{result["optimize"]["cover_text"]}</p>
        <p>标签：{', '.join(result["optimize"]["hashtags"])}</p>
    </div>

    <br>
    <a href="/">返回首页</a>

    </body>
    </html>
    '''

    return html


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
