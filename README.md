venv创建指令：python -m venv venv name(推荐 用户中文名称害死人)
虚拟环境名称一旦创建**切勿更改**，否则Fatal error in launcher:虚拟环境路径错乱，找不到pip.exe文件
切换虚拟环境指令
进入venv：终端输入venv\Scripts\Activate.ps1
进入venv-1：终端输入venv-1\Scripts\Activate.ps1

${file}：表示当前所在文件

同文件夹下引用a.py文件中函数b()--需要import a 使用时a.b()

pip使用镜像加快下载速度：pip install -i https://pypi.tuna.tsinghua.edu.cn/simple package_name

调用函数时确保 **输入输出变量类型一致性**

crtl + '+' 整体放大 crtl + '-' 整体缩小

Jupyter Notebook中修改了外部模块需要**重启**内核才能反应

"numba"模块中期望的数据类型为元组(元素值不能更改)而非列表