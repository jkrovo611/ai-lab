# ai-lab

学习用的实验仓库。规矩只有一条：**每两周必须有东西推上来。**

## 环境

- Python 3.12.10，虚拟环境在 `.venv`（不进仓库 —— 体积 133MB，clone 的人自己建）
- 已装：numpy / pandas / scikit-learn / matplotlib

```powershell
# 别人拿到这个仓库后，复现环境
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy pandas scikit-learn matplotlib
```

## 现在有什么

| 文件 | 说明 |
|---|---|
| `hello.py` | 环境自检：打印 Python / numpy / pandas 版本，算个 2+3，生成一个 3×4 随机矩阵 |

```powershell
.\.venv\Scripts\python.exe hello.py
```

预期输出：

```
Python: 3.12.10
numpy : 2.5.5
pandas: 3.1.2
2 + 3 = 5
随机矩阵形状: (3, 4)
```

## 进度

- [x] M0 环境（Python / uv / venv / Git / SSH）
- [ ] M1 Python 基础
- [ ] M2 数据三件套
- [ ] M3 机器学习
- [ ] M4 深度学习
- [ ] M5 LLM 应用
