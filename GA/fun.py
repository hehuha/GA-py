import numpy as np

"""
r       : r为ring的半径坐标∈(-d/2,d/2),d为透镜直径
dr      : 圆环间距
Chrom   : 当前种群的染色体集合
m       : 当前染色体
rings   : 圆环总数 
"""

def fun(r       : float,
        dr      : float,
        Chrom   : np.ndarray,
        m       : int,
        rings   : int) -> float:
    r = np.abs(r)
    if 0<=r<=rings*dr:
        t = int(np.floor(r/dr))
        if t<rings:         # 令边界上（t = rings）的z赋为0，避免因小数引起的误差条件判断错误
            z = Chrom[m,t]
        else:
            z = 0.0
    return z