
# Multi-Agent Content Automation MVP

一个可运行的多 Agent 协同内容生产系统 MVP。

## 功能

- 选题 Agent
- 脚本 Agent
- 分镜 Agent
- 优化 Agent
- FastAPI 接口
- 简易 Web UI

## 启动方式

```bash
pip install -r requirements.txt
python app.py
```

打开：

http://127.0.0.1:8000

## API

POST /generate

```json
{
  "topic": "新能源汽车"
}
```
