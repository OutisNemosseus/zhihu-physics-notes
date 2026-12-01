"""Human-reviewed assignment mappings and lecture excerpts (PDF page numbers)."""
# Snippets are excerpts, not replacement HW answers. Whitespace/comments may be omitted.
SOURCES = {
'function': ('L05',[5,9,12], '函数参数、默认值与多个返回值', '''def polarcoord(x, y):
    r = np.sqrt(x**2+y**2)
    phi = np.degrees(np.arctan2(y,x))
    return r, phi''', '以上摘录来自 p.12；p.5 解释函数结构，p.9 解释默认参数。'),
'import': ('L05',[19,20,21], '从另一个文件导入函数', '', '对应 ICA 5.2；保留被导入的 .py 文件，并放在同一文件夹。'),
'animation': ('L05',[30,31,32,33,34], '逐帧更新与 GIF 保存', '''from matplotlib.animation import FuncAnimation, PillowWriter
ani.save("animation.gif", writer=PillowWriter(fps=24))''', '摘录 p.34 的导入与保存语句；完整 update 函数见 p.32。图中变量和路径需要按 HW 改写。'),
'if': ('L06',[16,17], 'if / elif / else', '''a = 200
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")''', '摘录 p.17，省略旁注。条件和返回值在温度换算题中需要重新编写。'),
'match': ('L06',[22,23], 'match / case', '''def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"''', '摘录 p.22，省略旁注。需要 Python 3.10 或更新版本。'),
'loop': ('L07',[23,24,25], '循环遍历数组', '''for one_col in array1.T:
    sum_col_last = sum_col_prod
    sum_col_prod = sum_col_prod + one_col[0]*one_col[1]''', '摘录 p.25 的循环计算部分。该例按列遍历；HW 7.1 的输入每行是一组三角形数据，应改为按行取数据。'),
'nested': ('L07',[29], '二维数组与嵌套循环', '''def sqr_matrix(A):
    rows,cols = np.shape(A)
    new_matrix = np.zeros((rows,cols))
    for i in range(rows):
        for j in range(cols):
            new_matrix[i,j] = A[i,j]**2
    return new_matrix''', 'p.29 原例逐元素平方；HW 7.2 要改成“上方 + 左方”，并先把首行、首列设为 1。'),
'recursion': ('L07',[34], '递归：阶乘示例', '''def fact(n):
    if int(n) != n:
        raise Exception("n must be an integer")
    if n == 1:
        y = 1
    else:
        y = n*fact(n-1)
    return y''', 'p.34 老师讲的是阶乘，不是数字和。HW 7.3 的 %、// 和递归规则来自 HW 原题；1.0 也必须被拒绝，不能直接沿用本例的整数值检查。'),
'write_txt': ('L08',[18], 'with open 写入文本', '''with open("dataFile1.txt", "w") as f:
    f.write("x, y1, y2\u005cn")
    for i in range(len(x)):
        f.write(f"{x[i]:.2f}, {y1[i]:.2f}, {y2[i]:.2f}\u005cn")''', 'p.18 原例用两位小数；HW 8.1 要求五位小数，列名和自变量改为 theta。'),
'read_txt': ('L08',[21,22,23], '读取表头、拆分行、转换浮点数', '''for i, line in enumerate(lines):
    line_strings = line.strip().split(', ')
    x_r[i] = float(line_strings[0])
    y1_r[i] = float(line_strings[1])
    y2_r[i] = float(line_strings[2])''', '摘录 p.23。p.21–22 展示打开文件、跳过表头、readlines 及数组初始化。'),
'csv_write': ('L08',[32], 'DataFrame → CSV', '''data = {"x": x, "y1": y1, "y2": y2}
df1 = pd.DataFrame(data)
df1.to_csv("dataFile3.csv", index=False)''', 'p.32 原代码；HW 8.2 更换字典列名、函数参数及文件名。'),
'csv_read': ('L08',[35], 'CSV → 按列读取', '''df2 = pd.read_csv("dataFile3.csv")
x_r = df2["x"]
y1_r = df2["y1"]
y2_r = df2["y2"]''', 'p.35 原代码。参考程序额外使用 .to_numpy() 来满足题目返回 NumPy 数组的要求；这一步不冒充本页原代码。'),
'excel': ('L08',[39,43,44], '单工作表 Excel 写入与读取', '''data = {"x": x, "y1": y1, "y2": y2}
df1 = pd.DataFrame(data)
df1.to_excel("dataFile5.xlsx", sheet_name="Sin_Data", index=False)''', '摘录 p.39（该页代码确实写 dataFile5.xlsx）；读取方法见 p.43–44。HW 8.3 使用题目规定的文件名、函数名和工作表参数。'),
'excel_multi': ('L08',[41,44], '一个 ExcelWriter，多张工作表', '''with pd.ExcelWriter("dataFile5.xlsx") as writer:
    df_y1.to_excel(writer,sheet_name="y1(x)",index=False)
    df_y2.to_excel(writer,sheet_name="y2(x)",index=False)

# 下方两行摘录自 p.44
df3 = pd.read_excel("dataFile5.xlsx",sheet_name="y1(x)")
df4 = pd.read_excel("dataFile5.xlsx",sheet_name="y2(x)")''', '写入摘录 p.41，读取摘录 p.44；中间中文注释是本页加的出处说明。HW 8.4 改为 y1(theta)、y2(theta)。'),
'plot': ('L03',[29,32,33], '图例、轴标签、网格与跨列子图', '', 'p.29 Example 5 展示完整绘图调用；p.32 讲一个子图跨多个位置，HW 8.4 顶部子图应跨两列。以下保留课件原页供逐行对照。'),
'solve': ('L09',[6,7,8], '线性方程组求解', 'C = np.linalg.solve(A,B)', '摘录 p.7。老师以弹簧系统说明；HW 9.1 的 4×4 系数矩阵及电压列向量来自作业第 1 页。'),
'diff': ('L09',[15,17], '前向差分', '''dx = np.diff(xs)
dt = np.diff(ts)
dxdt = dx/dt''', '摘录 p.17 的 13–14、21 行。该页 22 行重新 linspace 的画法会错放前向差分时间点；本页修正为 ts[:-1]，并明确这是修正。'),
'trap': ('L09',[25,26,27,28], '梯形积分与分段面积图', '''from scipy import integrate
I = integrate.trapezoid(y, x)''', '摘录 p.25；p.26 的 drawtrap 负责梯形边界，p.27 计算近似积分与误差，p.28 展示 4、8、16、32 段。'),
'poly': ('L09',[51,52], '多项式最小二乘拟合', '''degree = 3
coefficients = np.polynomial.Polynomial.fit(x, y, degree).convert().coef
polynomial = np.polynomial.Polynomial(coefficients)
y_pred = polynomial(x)
st = np.sum((y - np.mean(y))**2)
sr = np.sum((y - y_pred)**2)
r2 = (st - sr)/st''', '摘录 p.52，省略打印与旁注。ICA 9.4 用三次，HW 9.4 必须改为八次；直接调用 fit 返回的 Polynomial 对象也可正确计算。'),
'array': ('L02',[29,58], 'linspace、三角函数与弧度', '', 'HW 8 的公式、100 个点及 0 到 4π 来自作业；本课件提供 linspace / sin / cos 等基础用法。'),
}
# hw, paired ICA, PDF page, title, conceptual connection, source keys, caution
PAIRS = [
('5_1','5_1',1,'极坐标两点距离','把数学公式封装成函数：输入参数 → 计算 → return。',['function','array'],'角度输入是度，代入 cos 前先转弧度；按题目公式得 5.8460568678，四舍五入至四位小数为 5.8461；原 PDF 写 5.8460（截断差异）。'),
('5_2','5_3',2,'圆柱表面积与体积','一次传入数组，返回多组结果，再拆开画两张子图。',['function','plot'],'r=12、h=25 的数值测试和 r=0…10、h=15 的绘图是两组不同输入。'),
('5_3','5_3',3,'椭圆上下两半','复用默认参数与多返回值，把 h、k 当作中心坐标。',['function','plot'],'原题 x∈[-a,2a]=[-6,12]；实数椭圆只存在于 [-3,9]。本程序保留题目 x 范围，区间外用 NaN，避免错误地把负根号强行裁成 0。'),
('6_1','6_1',1,'对数曲线动画','沿用初始化对象、逐帧 update 和 PillowWriter 保存流程。',['animation'],'老师示例末端 y≈24.98，因此采用自然对数 np.log；不是 np.log10。下方提供最终帧和实际生成的 GIF。'),
('6_2','6_2',2,'温度换算 · if / elif','从长度单位分支迁移到 F、C、K、R 温标。',['if','function'],'温度换算有偏移量，不能只乘比例。已核对四种温标的全部 16 种输入/输出组合。'),
('6_3','6_3',2,'温度换算 · match','数值公式与 HW 6.2 相同，用 match / case 分派。',['match','function'],'case _ 处理无效单位。另附 ICA 6.4，说明如何调用前面已经写好的函数。'),
('7_1','7_1',1,'按行计算三角形面积','每行是一组输入，返回 n×1 的 NumPy 列数组。',['loop','function'],'ICA 的已有版本使用数组运算；HW 明确要求循环，不能直接复制向量化写法。角度须转弧度。原 PDF 第四个示例写 8.836，但按 0.5×5×5×sin(45°) 得 8.8388348，三位小数为 8.839。'),
('7_2','7_2',2,'Pascal 矩阵','保留双重循环，把每格公式改成上方加左方。',['nested'],'首行与首列全为 1；从第二行第二列开始递推，分别输出 4×4 与 7×7。'),
('7_3','7_3',2,'递归求整数各位和','ICA 展示数列递推；HW 递归语法真正对应 L07 的阶乘示例。',['recursion'],'ICA 7.3 并未要求递归，其现有代码用循环；HW 7.3 禁止循环。用 %10 取末位、//10 缩小输入，并拒绝 float（包括 1.0）。'),
('8_1','8_1',1,'文本文件读写','把 ICA 的曲线数据改成题目给定的两条三角函数，保留逐行写读结构。',['write_txt','read_txt','array','plot'],'100 个点，theta 从 0 到 4π；逗号加空格分隔，五位小数，第一行是列名。写出再读回，比较两幅图。'),
('8_2','8_2',2,'CSV 文件读写','保留 DataFrame → to_csv → read_csv 的完整往返。',['csv_write','csv_read','array','plot'],'文件 sinusoidal_2.csv；列 theta、y1、y2，index=False 避免多出索引列。'),
('8_3','8_3',3,'单工作表 Excel','把文件名和 sheetname 作为函数参数传入。',['excel','csv_read','array','plot'],'文件 sinusoidal_3.xlsx。读取时使用写入的同一个工作表名称，返回三列数组。'),
('8_4','8_4',4,'多工作表 Excel','同一个 ExcelWriter 写两张表，再分别读取并画图。',['excel_multi','plot','array'],'文件 sinusoidal_4.xlsx；工作表必须命名 y1(theta)、y2(theta)。上方原图跨两列，下方分别显示两张表读回的曲线。'),
('9_1','9_1',1,'电路网孔与电阻电流','把弹簧方程的 A·C=B 改为四个网孔方程。',['solve'],'四个网孔电流不是八个电阻电流。共享电阻取相邻网孔之差；负号表示相对选定参考方向反向。'),
('9_2','9_2',2,'电荷与前向差分电流','把位移/速度改为电荷/电流，保留 np.diff。',['diff','plot'],'20 个采样点产生 19 个前向差分值，画在 t[:-1] 上；精确电流是 2π cos(2πt)。'),
('9_3','9_3',3,'梯形积分计算电荷','换掉被积函数、上下限，保留四种分段和误差比较。',['trap','plot'],'区间 [-0.25,0.25]，真值 2 C。N 表示段数，因此需要 N+1 个节点。'),
('9_4','9_4',4,'八次多项式拟合','复用 CSV 读入与 Polynomial.fit，把 degree=3 改成 8。',['csv_read','poly'],'必须使用 HW 数据文件，而非 ICA 数据。平滑曲线要在密集 x 网格上计算；不能把 convert().coef 当作降幂系数传给 np.polyval。'),
]
