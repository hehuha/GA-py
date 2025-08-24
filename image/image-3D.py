from mpl_toolkits.mplot3d import Axes3D #3D工具注册给matplotlib
import numpy as np
import matplotlib.pyplot as plt

f_x = 1
f_y = 1
N   = 300 #采样点数
L   = 1.0 #无论边界

x   = np.linspace(-L/2,L/2,N)
y   = np.linspace(-L/2,L/2,N)
X,Y = np.meshgrid(x,y)          #meshgrid()生成二维网格点 （X，Y）表示二维坐标
Z   = np.sin(2*np.pi*(f_x*X+f_y*Y))
"""
    projection ='3d'一定为小写，不然不能识别
"""

fig = plt.figure(figsize=(6,5)) #新建一个画布，figsize 控制英寸宽高。
ax  = fig.add_subplot(111,projection='3d') #subplot 画布下子图
#plot_surface 把 (X, Y, Z) 三个 2-D 数组连成曲面。
#   - cmap='viridis'：用彩色映射振幅高度。
#   - linewidth=0：去掉网格线，更光滑。
#   - antialiased=True：边缘抗锯齿。
surf= ax.plot_surface(X,Y,Z,cmap='viridis',linewidth=0,antialiased=True)
ax.set_xlabel('x (mm)')
ax.set_ylabel('y (mm)')
ax.set_zlabel('Amplitude')
ax.set_title('3-D view: sin[2π(1·x + 1·y)]')
fig.colorbar(surf,shrink=0.5,aspect=8)
plt.show()