import numpy as np
import matplotlib.pyplot as plt

f_x = 5
f_y = 3
N   = 512 #采样点数
L   = 1.0 #无论边界

x   = np.linspace(-L/2,L/2,N)
y   = np.linspace(-L/2,L/2,N)
X,Y = np.meshgrid(x,y) #meshgrid()生成二维网格点

z = np.sin(2*np.pi*(f_x*X+f_y*Y))

#二维图形亮暗程度反应了z=sin（）值大小
plt.figure(figsize=(5,5))
plt.imshow(z,extent=(-L/2, L/2, -L/2, L/2),cmap='gray',origin='lower')
plt.colorbar(label='z_value')
plt.title(f'2D sin(2pi (f_x x+f_y y)\n(f_x={f_x}, f_y={f_y})')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
plt.show()