import numpy as np
import crtbp
import accelerate
#参数初始化
Nind    = 300
maxgen  = 50
rings   = 200
x       = 400           #um
dr      = x/200/2       #ring间隔
la      = 0.488/1.333   #波长/折射率（介质）
hh      = 4             #焦距步长

#焦点位置
zf1=2000
zf2=2000+3
# zf3=2000+3+hh*1
# zf4=2000+3+hh*2
# zf5=2000+3+hh*3
# zf6=2000+3+hh*4
# zf7=2000+3+hh*5
# zf8=2000+3+hh*6
# zf9=2000+3+hh*7
# zf10=2000+3+hh*8

#网格划分
N       = 1024*10

#生成空间域坐标xn 
n       = np.linspace(-N/2,N/2-1,N)
deltax  = x/N               # 采样间隔
f       = 1/deltax          # **采样率：f = 1/T T为周期（长度）**
xn      = x*(n/N)           # n/N归一化

#波数（rad/m）
k       = 2*np.pi/la
kr      = 2*np.pi*(n/N)*f   # **圆，kr² = kx²+ky²** kr = 2pi*fr、归一化频率：fr = n/N*f 
kz2     = k**2-kr**2
kz2     = np.where(kz2<0,0,kz2)
kz      = np.sqrt(kz2)

#种群初始化
Chrom,_,_   = crtbp.crtbp(Nind,rings)
trace       = np.zeros([maxgen,3]) #记录每一代指标

#计算波前->复振幅
r_abs   = np.abs(xn)
t       = np.floor(r_abs/dr).astype(int)
t       = np.minimum(t,rings-1) # rings-1为Chrom的列数，避免t=200超过最大索引数
U0      = np.empty([Nind,N])    # 存储每个个体初始波前分布的矩阵
U0      = Chrom[:,t] #对每一行应用列索引t-> 列表t的范围为0-199对应Chrome的每一列，将t内元素作为列索引在Chrom[:,t]找到元素填入U0

#FFT->角谱
A0      = accelerate.fast_ac(U0, kr, xn, Nind, N)

#空间传递函数
zf2      = 2000+3                   # 焦点位置
Hf2      = accelerate.fast_H(N,kr,kz,xn,zf2)

#角谱A(kx,ky,kz)在z=zf2位置
z       = np.arange(1390,1450,0.05) # 定义了光场强度观察的范围，表示在透镜光场传播方向z轴上的观察范围
z_l     = z.shape
