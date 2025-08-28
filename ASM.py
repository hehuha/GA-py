import numpy as np
import matplotlib.pyplot as plt

# 物理参数
λ   = 632.8e-9       # 波长（He-Ne 激光）
k   = 2*np.pi/λ      # 波数
z   = 10e-3          # 传播距离 10 mm

# 采样网格
N   = 512            # 像素数
L   = 5e-3           # 物理边长 5 mm
dx  = L/N            # 像素尺寸
x   = y = np.linspace(-L/2, L/2-dx, N)
X, Y = np.meshgrid(x, y)

# 空间频率网格
dk  = 2*np.pi/L
kx  = ky = np.fft.fftshift(np.fft.fftfreq(N, d=dx)) * 2*np.pi
KX, KY = np.meshgrid(kx, ky)

# 初始场：一个圆孔（直径 1 mm）
r           = np.sqrt(X**2 + Y**2)
U0          = np.zeros_like(X, dtype=complex)
U0[r<0.5e-3] = 1.0

# (1) 先傅里叶变换 → 得到角谱 A(kx,ky)
A0          = np.fft.fftshift(np.fft.fft2(U0))

# (2) 乘自由空间传递函数
k_sq        = KX**2 + KY**2
kz          = np.sqrt(k**2 - k_sq.astype(complex))
H           = np.exp(1j*kz*z)          # 角谱传播核
A_prop      = A0 * H                   # 对角谱乘相位

# (3) 做逆傅里叶变换 → 得到传播后的场
U_z         = np.fft.ifft2(np.fft.ifftshift(A_prop))

# 可视化
plt.figure(figsize=(12,4))
plt.subplot(131); plt.imshow(np.abs(U0)**2, extent=[x[0]*1e3,x[-1]*1e3,y[0]*1e3,y[-1]*1e3])
plt.title('Initial |U(x,y,0)|²'); plt.xlabel('x [mm]'); plt.ylabel('y [mm]')

plt.subplot(132); plt.imshow(np.abs(U_z)**2, extent=[x[0]*1e3,x[-1]*1e3,y[0]*1e3,y[-1]*1e3])
plt.title('Propagated |U(x,y,z)|²'); plt.xlabel('x [mm]'); plt.ylabel('y [mm]')

plt.subplot(133); plt.plot(x*1e3, np.abs(U0[int(N/2),:])**2, label='|U0|²')
plt.plot(x*1e3, np.abs(U_z[int(N/2),:])**2, label='|U_z|²')
plt.legend(); plt.xlabel('x [mm]'); plt.title('Cross-section')
plt.tight_layout(); plt.show()