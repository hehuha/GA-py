from numba import jit, prange
import numpy as np
#加速角谱A(kx,ky,0)计算
@jit(nopython=True, parallel=True)
def fast_ac(T0   : np.ndarray,
            kr   : np.ndarray, 
            xn   : np.ndarray, 
            Nind : int,
            N    : int) -> np.ndarray:
    
    T1 = np.zeros((Nind, N), dtype=np.complex128) # 初始化波前角谱矩阵
    pha_factor = np.zeros((N, N), dtype=np.complex128)
    
    # 预计算相位因子
    for i in prange(N):
        for j in prange(N):
            pha_factor[i, j] = np.exp(-1j * kr[i] * xn[j])
    
    # 计算结果
    for n in prange(N):
        for i in prange(Nind):
            # 手动实现梯形积分以获得最佳性能
            integral = 0.0 + 0.0j
            for j in range(N-1):
                y_val = T0[i, j] * pha_factor[n, j]
                y_val_next = T0[i, j+1] * pha_factor[n, j+1]
                integral += (y_val + y_val_next) * (xn[j+1] - xn[j]) * 0.5
            T1[i, n] = integral
    
    return T1

# 使用示例
# T1 = fast_angular_spectrum(T0, kr, xn, Nind, N)

#计算光波经过透镜和自由空间的传递函数
@jit(nopython=True, parallel=True)
def fast_H(N    : int,
           kr   : np.ndarray,
           kz   : np.ndarray, 
           xn   : np.ndarray, 
           z    : int) -> np.ndarray:
    
    '''
    透镜相位调制作用    : exp(1j*kr*xn(n))
    光波在自由空间中传播: exp(1j*kz*z)
    '''
    H1  = np.zeros((N,N),dtype=np.complex128)
    for n in prange(N):
        H1[n,:] = np.exp(1j*kr*xn[n])*np.exp(1j*kz*z)
    return H1

#计算焦斑光强--点扩散函数PSF
@jit(nopython=True, parallel=True)
def fast_PSF(A0: np.ndarray, 
             Hf2: np.ndarray, 
             kr: np.ndarray, 
             n1: np.ndarray) -> np.ndarray:
    """
    计算点扩散函数(PSF)
    
    参数:
    A0 : 输入角谱
    Hf2 : 空间传递函数
    kr : 频率坐标
    n1 : 用于计算的索引范围
    
    返回:
    PSF1 : 点扩散函数结果
    """
    Nind,N = A0.shape
    PSF1 = np.zeros((Nind,N),dtype=np.complex128)
    for n in n1:
        A1        = A0 * Hf2[n, :]
        PSF1[:,n] = np.abs(np.trapezoid(A1, kr, axis=1))**2
    return PSF1