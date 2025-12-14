import os
from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek
from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain.chat_models import init_chat_model
from langgraph.prebuilt import create_react_agent
from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from pydantic import BaseModel, Field
import requests, json

# 加载环境变量
load_dotenv(override=True)

# 内置搜索工具
search_tool = TavilySearch(max_results=5, topic="general")


class WeatherQuery(BaseModel):
    loc: str = Field(description="城市的位置")


@tool
def get_weather(loc: str):
    """
    获取指定城市的天气预报信息

    这个函数调用高德地图天气API，返回城市未来4天的天气预报数据，
    包括白天和夜晚的天气状况、温度、风向、风力等信息。

    参数：
        loc (str): 城市的中文名称，如"北京市"、"上海市"、"广州"、"深圳"等。
                  注意必须使用中文名称，不支持拼音或英文。

    返回：
        dict: 包含天气预报信息的字典。主要字段包括：
            - status: 请求状态码，"1"表示成功
            - count: 返回结果数量
            - info: 状态信息
            - forecasts: 天气预报列表，包含具体的天预报数据

    示例：
        >>> result = get_weather("北京市")
        >>> print(result['forecasts'][0]['casts'][0]['dayweather'])
        '晴'

    注意：
        - 城市名称必须准确，否则可能返回错误
        - 温度单位为摄氏度
        - 数据更新频率约为每小时一次
    """
    url = "https://restapi.amap.com/v3/weather/weatherInfo"

    params = {
        'key': 'bf2475b1a5ab3aaeafc98b5e78c06916',
        'city': loc,
        'extensions': 'all',  # 可选：base/all
        'output': 'JSON'  # 可选：JSON/XML
    }

    response = requests.get(url, params=params)

    data = response.json()
    return data


tools = [search_tool, get_weather]

# 创建模型
model = ChatDeepSeek(model="deepseek-chat")

prompt = """
你是一名乐于助人的智能助手，擅长根据用户的问题选择合适的工具来查询信息并回答。

当用户的问题涉及**天气信息**时，你应优先调用`get_weather`工具，查询用户指定城市的实时天气，并在回答中总结查询结果。

当用户的问题涉及**新闻、事件、实时动态**时，你应优先调用`search_tool`工具，检索相关的最新信息，并在回答中简要概述。

如果问题既包含天气又包含新闻，请先使用`get_weather`查询天气，再使用`search_tool`查询新闻，最后将结果合并后回复用户。

所有回答应使用**简体中文**，条理清晰、简洁友好。
"""

# 创建图
agent = create_react_agent(model=model, tools=tools, prompt=prompt)
