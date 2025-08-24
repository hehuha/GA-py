import numpy as np
from typing import Sequence
"""
Nind--种群总数（染色体数目）        |
Lind--个体（每条染色体）基因数目    |
Base--基因类型(二元相位型,每个ring只有0/1两个值) |(2--二进制0 1,3--三进制0 1 2）
"""

#Create Random Binary Population
def crtbp(Nind: int,
          Lind: int|None = None,
          Base: Sequence[int]|int|None = None) ->tuple[np.ndarray,int,np.ndarray]:
    #参数一致性解析 
    #参数输入 crtbp(50,10),默认2进制;
    #        crtbp(50,[2,3,4]),Lind为3,BaseV = 2 3 4
            
    if np.isscalar(Lind):
        Lind  = int(Lind)
        if Base == None:
            BaseV = np.full(Lind,2,dtype=int)
        else:
            BaseV = np.asarray(Base,dtype=int)
    else:
        BaseV = np.asarray(Lind,dtype=int)
        Lind  = BaseV.size
    #生成染色体 随机生成Nind×Lind矩阵∈（0,1），然后乘以BaseV（进制数），floor向下取整1.0，2.0，……。再规定为整数
    Chrom = np.floor(np.random.rand(Nind,Lind)*BaseV).astype(int)
    return Chrom,Lind,BaseV

# 函数                      作用
# np.isscalar()        判断是否为标量（1×1）       Sequence序列（1×n）
# np.full()            创建指定大小的矩阵 
# np.asarry()          完全复制第一个参数（类型：向量）          