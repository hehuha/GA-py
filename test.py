import numpy as np
import sys,os
sys.path.append(os.path.join(os.path.dirname(__file__),'GA'))
sys.path.append(os.path.join(os.path.dirname(__file__),'toolbox'))
from crtbp import crtbp
from fun import fun

#region crtbp.py测试
# a = np.array([[1,2,5],[2,5,8],[5,2,9]])
# b = np.full([2,3],3)
# b1 = np.full(5,2)
# c = np.random.rand(3,3)

# d1 = np.floor(a*c)
# d  = np.floor(a*c).astype(int)
# #d和d1类型不同
# #print(d1.dtype,d.dtype)
# #换行处理，f""转换为字符串，\n换行转义字符
# #print(f"{d}\n\n{d1}")

# #这里处理chrom为一个元组，chrom[0] = chrom,chrom[1] = Lind,chrom[3] = BaseV
# chrom = crtbp(10,3,[2,4,5])
# print(chrom)
#endregion

#region fun.py
'''
np.vstack() 沿垂直方向堆叠
np.hstack() 沿水平方向堆叠
'''
chrom,_,_= crtbp(10,4)
chrom1 = np.hstack([np.zeros((10,0)),chrom])
print(f"{chrom}\n\n{fun(0.2,0.1,chrom1,2,10)}")
#endregion