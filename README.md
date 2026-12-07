# 中国核电地理信息系统（China Nuclear Power GIS）

一个极简的中国核电站空间分布研究网站：Flask + Leaflet + CSV，零数据库、零 API Key，可直接本地运行，也可一键部署到 Render。

## ✨ 功能

- 全屏中国地图（OpenStreetMap 底图），标记所有核电站点位
- 点位按状态区分颜色：🟢 在运 / 🟠 在建 / ⚪ 核准待建
- 点击点位弹出信息框：名称、省份、装机容量、机组数量、经纬度
- 侧边栏筛选：省份下拉框 + 状态多选复选框，地图实时更新
- 统计面板：当前筛选结果的总装机容量（GW）、总机组数、涉及省份数
- 一键导出当前筛选结果为 CSV（含 BOM，Excel 直接打开不乱码）

## 📁 项目结构

```
china-nuclear-gis/
├── app.py                # Flask 后端：读取 CSV、提供 /api/plants、渲染前端
├── requirements.txt      # 依赖：Flask + gunicorn
├── render.yaml           # Render 蓝本（可选，部署时自动识别）
├── README.md
├── static/
│   └── data/
│       └── plants.csv    # 核电站数据（唯一的“数据库”，可直接编辑扩展）
└── templates/
    └── index.html        # 前端：Leaflet 地图 + 筛选 + 统计 + CSV 导出
```

## 🚀 本地运行

```bash
cd china-nuclear-gis
pip install -r requirements.txt
python app.py
# 打开 http://127.0.0.1:5000
```

## 🌍 部署到 Render（推荐，免费额度）

1. 把本目录推送到 GitHub 仓库（根目录需含 `requirements.txt`、`app.py`、`templates/`、`static/`）
2. Render 控制台 → New → **Web Service** → 连接你的 GitHub 仓库
3. 关键配置（若使用了随附的 `render.yaml`，填空后会自动填充）：
   - **Build Command**：`pip install -r requirements.txt`
   - **Start Command**：`gunicorn app:app -b 0.0.0.0:$PORT`
4. 部署完成后即可获得公网 URL

> 部署到 Vercel 也可（Python 运行时），但 Vercel 更偏 JS 生态，用 Flask 时建议仍以 Render 为主，配置最简单。

## 📊 数据扩展

所有点位数据都在 `static/data/plants.csv`，字段：

```
id,name,province,latitude,longitude,status,capacity_mw,units
```

- `status` 枚举：`operational`（在运）、`under_construction`（在建）、`approved`（核准待建）
- 用 Excel 直接增删行即可，无需改后端代码；重启或刷新页面即生效

> ⚠️ 当前 `plants.csv` 中为 5 条**示例数据**（经纬度/容量为示意值），正式使用前请核对替换为权威来源数据。