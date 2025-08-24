import pyqtgraph as pg
import pyqtgraph.opengl as gl
import numpy as np

# Qt 的任何界面元素（如 GLViewWidget）必须在 QApplication 实例创建之后才能生成。
pg.mkQApp()

# 数据准备
f_x, f_y = 0.5, 0.5
L, N = 5.0, 500
x = np.linspace(-L/2, L/2, N)
y = np.linspace(-L/2, L/2, N)
X, Y = np.meshgrid(x, y)
Z = np.sin(2*np.pi*(f_x*X + f_y*Y))

#创建画窗
w = gl.GLViewWidget()
w.setGeometry(0,0,720,760)
# 1改背景色（灰一点）
w.setBackgroundColor(60, 60, 60)    # RGB 0-255
z_color = (Z - Z.min()) / np.ptp(Z) * 0.1   # 0-0.1 区间，避免过饱和
w.show()

grid = gl.GLGridItem()
grid.scale(1,1,1)
w.addItem(grid)

# GLSurfacePlotItem：把二维网格 (x,y,Z) 渲染成 彩色曲面。
# shader='heightColor'：OpenGL 着色器，用高度（Z 值）自动映射颜色，越高峰颜色越暖，谷底越冷。
# shader='shaded' 带光照
p = gl.GLSurfacePlotItem(x=x, y=y, z=Z, shader='heightColor')
w.addItem(p)
pg.exec()   # PyQt5/PySide2/PySide6 通用