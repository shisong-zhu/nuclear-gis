# -*- coding: utf-8 -*-
"""
中国核电地理信息系统（China Nuclear Power GIS）
==================================================
轻量级 Flask 后端：
  - 直接读取 static/data/plants.csv 作为数据源（免数据库，零运维）
  - 提供 /api/plants 返回 JSON 供前端 Leaflet 地图消费
  - 渲染 templates/index.html 前端页面

本地运行：  python app.py          -> http://127.0.0.1:5000
生产运行：  gunicorn app:app -b 0.0.0.0:$PORT   （Render 等平台）
"""

import csv
import os

from flask import Flask, jsonify, render_template

# 数据文件路径：与 app.py 同级的 static/data/plants.csv
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "static", "data", "plants.csv")

app = Flask(__name__)


def load_plants():
    """从 CSV 加载全部核电站记录，返回 list[dict]。

    - 使用 utf-8-sig 编码，兼容 Excel 保存的含 BOM 的 CSV
    - 数值字段（latitude/longitude/capacity_mw/units）转为 float/int
    """
    plants = []
    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["id"] = int(row["id"])
            row["latitude"] = float(row["latitude"])
            row["longitude"] = float(row["longitude"])
            row["capacity_mw"] = float(row["capacity_mw"])
            row["units"] = int(row["units"])
            plants.append(row)
    return plants


@app.route("/")
def index():
    """主页：返回前端页面。"""
    return render_template("index.html")


@app.route("/api/plants")
def api_plants():
    """数据 API：前端地图/筛选/统计/导出统一从这里取数。"""
    return jsonify(load_plants())


if __name__ == "__main__":
    # 本地开发：直接运行 python app.py
    # host=0.0.0.0 便于局域网访问，debug 仅本地开发开启
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)