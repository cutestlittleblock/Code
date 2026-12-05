#=========计算包=========#
"""
计算包\n
基于浮点数缩放为大整数进行计算\n
函数传参规则:字符串为原始数值,整数和浮点数为缩放后的数值,元组为(实部,虚部)的复数,列表为[分子,分母]的分式\n
传入与返回值均为网格值(真值*zoom)的整数结果\n
方块函数为模块内调用且只由模块内一般函数传缩放后参数故无需内部缩放\n
"""
#=========计算包=========#
try:
    import pack
    pack.copyer(r"C:\Users\cutes\Desktop\copy\初等函数计算器","calculation.txt",(8,14))
except ModuleNotFoundError:pass
#调用打包复制工具(可删,以下为正文)
#=========计算包=========#
import transformer as t;import information
zoom=None;block_set={"reduce","arg","ipow","exp","arctan","arth","ln"}
class CalculateError(Exception):pass
#初始化声明

#---defblock---#

def Zoom(calfunc):
    """缩放装饰器用于给出缩放精度喵"""
    def wrapper(*args):
        """前面参数为运算数，最后一个参数为运算符喵"""
        information.c_Zoom
        global zoom
        zoom=10**t.P;cal=[]
        #参数初始化
        if calfunc.__name__ in block_set:return calfunc(*args)
        #方块函数调用直接传参
        for p in args:
            if isinstance(p,tuple) and p[1] == 0:p=p[0]
            cal.append(p if isinstance(p,int) else t.transint(p))
        #一般函数缩放转化传参
        return calfunc(*cal)
    return wrapper

#---defblock---#

@Zoom
def basic(x,o,y):
    """该函数用于进行基本四则及处理指对运算喵"""

    evaluation={
                "+":lambda x,y:x+y,"-":lambda x,y:x-y,
                "*":lambda x,y:x*y//zoom,"@":lambda x,y:x*y,
                "/":lambda x,y:reduce([x,y]),"//":lambda x,y:(x*zoom)//y,"%":lambda x,y:x%y,
                "^":lambda x,y:exponent(x,y),"~":lambda x,y:(ln(y)*zoom)//ln(x)
                }#推导式
    #初始化声明
    if isinstance(x,tuple) or isinstance(y,tuple):
    #复数运算
        if isinstance(x,list):x=(basic(x,"//",None),0)
        if isinstance(y,list):y=(basic(y,"//",None),0)
        #去分式
        x=x if isinstance(x,tuple) else (x,0);y=y if isinstance(y,tuple) else (y,0)
        xr,xi=x;yr,yi=y
        if o in ("+","-"):return (evaluation[o](xr,yr),evaluation[o](xi,yi))
        elif o in ("*","@"):return (evaluation[o](xr,yr)-evaluation[o](xi,yi),evaluation[o](xr,yi)+evaluation[o](xi,yr))
        elif o == "/":return (evaluation["//"](xr*yr+xi*yi,yi*yi+yr*yr),evaluation["//"](xi*yr-xr*yi,yi*yi+yr*yr))
        elif o == "^":return exponent(x,y)
        elif o == "~":return basic(ln(y),"//",ln(x))
        else:raise CalculateError("复数不能整除喵" if o=="//" else "复数不能取模喵")

    if isinstance(x,list) or isinstance(y,list):
    #分式运算
        x=x if isinstance(x,list) else [x,zoom];y=y if isinstance(y,list) else [y,zoom]
        sorx,dendx=x;sory,dendy=y
        if o in ("+","-"):return reduce([basic(sorx*dendy,o,sory*dendx),dendx*dendy])
        if o in ("*","@"):return reduce([sorx*sory,dendx*dendy])
        if o == "/":return reduce([sorx*dendy,dendx*sory])
        if o == "^":return reduce([exponent(sorx,y),exponent(dendx,y)])
        if o == "~":return basic([ln(sory)-ln(dendy),"//",ln(sorx)-ln(dendx)])
        if o == "//":return (x[0]*zoom)//x[1]
        if o == "%":return basic(x,"//",None)%basic(y,"//",None)

    else:return evaluation[o](x,y)
    #实数运算

#---defblock---#

@Zoom
def reduce(x):
    """
    方块函数\n
    约化函数用于约化分式或zoom尺度上的小数喵\n
    """
    if not isinstance(x,list):x=[x,zoom]
    #小数分式化
    sor,dend=x;gcd=1
    if isinstance(sor,tuple) or isinstance(dend,tuple):return basic(sor,"/",dend)
    #复数遣返
    if dend < 0:sor,dend=-sor,-dend
    #分母恒正
    if dend == 0:raise ZeroDivisionError
    #初始化声明
    p,q=absolute(sor),absolute(dend)
    while q != 0:p,q=q,p%q
    gcd=p;x=[sor//gcd,dend//gcd]
    #约化分式
    return x

#---defblock---#

@Zoom
def arg(z):
    """
    方块函数\n
    辐角函数用于转化复数极坐标辐角喵\n
    """
    r,i=z
    if r == 0:return ((pi()//2) if i > 0 else (-pi()//2))
    #实部为0时辐角为±pi/2
    if r > 0:return arctan(i*zoom//r)
    else:return ((pi()+arctan(i*zoom//r)) if i >= 0 else (-pi()+arctan(i*zoom//r)))
    #II,III象限辐角回归:II:pi-|arctan(i/r)|,III:-pi+|arctan(i/r)|

#---defblock---#

@Zoom
def ipow(x,y):
    """
    方块函数\n
    整数幂函数用于计算整数次方喵\n
    """
    if y < 0:return zoom*zoom//ipow(x,-y)
    #倒数处理:x^-y=1/x^y;(x^-y)*zoom=zoom*zoom//(x^y)
    xy=zoom
    while y:
        if y&1:xy=xy*x//zoom
        x=x*x//zoom;y >>= 1
    return xy

#---defblock---#

@Zoom
def exp(x):
    """
    方块函数\n
    自然指数函数用于计算e的x次方喵\n
    """
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    Rn=10**(t.P-t.precision-3)
    if not isinstance(x,tuple):
    #实数域自然指数处理
        n=0;T=zoom;expx=zoom;I=x//zoom;D=x%zoom
        while T >= Rn:
            if x == zoom:D=zoom
            #e的初始化
            n+=1;T=T*D//(zoom*n);expx+=T
            #T{n}=x^n/n!;Tn=T{n-1}*x/n--ZOOM-->Tn=T{n-1}*x//(zoom*n)
            #首项自带缩放,后续项去缩放
        return (ipow(e(),I)*expx//zoom if x!=zoom else expx)
    else:
    #复数域自然指数处理
        z=x;r,i=z
        I=r//zoom;D=r%zoom;i%=2*pi();z=(D,i)
        n=0;T=(zoom,0);expz=(zoom,0)
        while T[0]*T[0]+T[1]*T[1] >= Rn*Rn:
            n+=1;T=basic(T,"*",basic(z,"/",zoom*n));expz=basic(expz,"+",T)
        expz=basic(ipow(e(),I),"*",expz)
        return expz

#---defblock---#

@Zoom
def arctan(x):
    """
    方块函数\n
    反正切函数用于计算arctan(x)喵\n
    """
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    Rn=10**(t.P-t.precision-3)
    n=0;T=x;atanx=x
    if not isinstance(x,tuple):
    #实数域反正切处理
        if abs(x) == zoom:return ((pi()//4) if x > 0 else (-pi()//4))
        if abs(x) > zoom:return ((pi()//2-arctan(zoom*zoom//x)) if x > 0 else (-pi()//2-arctan(zoom*zoom//x)))
        #x=±1时arctan(1)=±pi/4,|x|>1时利用恒等式atan(x)=±pi/2-atan(1/x),绕开大量(约10^(p+3)项)递推
        while T >= Rn or T <= -Rn:
            n+=1;T=-T*x*x*(2*n-1)//(zoom*zoom*(2*n+1));atanx+=T
            #T{n}=(-1)^n*x^(2n+1)/(2n+1);T{n}=-T{n-1}*x^2*(2n-1)/(2n+1)--ZOOM-->T{n}=-T{n-1}*x*x*(2n-1)//(zoom*zoom*(2n+1))
            #首项自带缩放,后续项去缩放
        return atanx
    else:
    #复数域反正切处理
        z=x;r,i=z
        if r == 0 and absolute(i) == zoom:raise CalculateError("反正切函数在±i处为无定义极点喵,趋于±∞喵")
        r,i=arth((-i,r))
        return (i,-r)#arctan(z)=arth(iz)/i=-i*arth(iz)
  
#---defblock---#

@Zoom
def arth(x):
    """
    方块函数\n
    反双曲正切函数用于计算arth(x)喵\n
    """
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    Rn=10**(t.P-t.precision-3)
    n=0;T=x;arthx=x
    if not isinstance(x,tuple):
    #实数域反双曲正切处理
        if absolute(x)<=zoom:
            if absolute(x)==zoom:raise CalculateError("反双曲正切函数在±1处为无定义极点喵,趋于±∞喵")
            while T>=Rn or T<=-Rn:
                n+=1;T=T*x*x*(2*n-1)//(zoom*zoom*(2*n+1));arthx+=T
                #T{n}=x^(2n+1)/(2n+1);T{n}=T{n-1}*x^2*(2n-1)/(2n+1)--ZOOM-->T{n}=T{n-1}*x*x*(2n-1)//(zoom*zoom*(2n+1))
                #首项自带缩放,后续项去缩放
        else:arthx=basic(basic(ln(zoom+x),"-",ln(zoom-x)),"/",2*zoom)
        #超实数域定义转复数域莫比乌斯变换:arthx=0.5ln((1+x)/(1-x))=0.5(ln(1+x)-ln(1-x))=0.5(ln(zoom+x)-ln(zoom-x))
        return arthx
    else:
    #复数域反双曲正切处理
        z=x;arthz=basic(basic(ln(basic(zoom,"+",z)),"-",ln(basic(zoom,"-",z))),"/",2*zoom)
        #复数域莫比乌斯变换:arthz=0.5ln((1+z)/(1-z))=0.5(ln(1+z)-ln(1-z))=0.5(ln(zoom+z)-ln(zoom-z))
        return arthz

#---defblock---#

@Zoom
def ln(x):
    """
    方块函数\n
    自然对数函数用于计算ln(x)喵\n
    """
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    if x == 2*10**t.P:return 2*arth([1,3])                     
    #ln2,ln10的特殊值处理
    lnx=None;k=0
    if isinstance(x,tuple):
    #复数域自然对数处理
        z=x;r,i=z
        return (ln((r*r+i*i)//zoom)//2,arg(z))
        #lnz=ln(r*e^iθ)=ln(|z|*e^(iarg(z)))=ln(|z|)+iarg(z)=0.5ln(r^2+i^2)+iarg(z)=(0.5ln((r*r+i*i)//zoom),arg(z))
    else:
    #实数域自然对数处理
        if x==0:raise CalculateError("对数函数在0处为无定义极点喵,log0趋于负∞喵")
        if 0<x<zoom:lnx=-ln(zoom*zoom//x)
        #x<1时利用恒等式ln(x)=-ln(1/x)缩放,绕开大量递推
        if x<0:return (ln(-x),pi())
        #超实数域定义转复数域        
        else:
            while x > 2*zoom:
                x//=2;k+=1
            #x>2时利用lnx=kln2+ln(x/2^k)的恒等式,将x缩小到[1,2]区间内
            lnx=ln2()*k+arth((x-zoom)*zoom//(x+zoom))*2
            #莫比乌斯变换:lnx=2*arth((x-1)/(x+1))
            return lnx

#---defblock---#

@Zoom
def exponent(x,y):
    """幂函数用于计算乘方喵"""
    information.c_exponent
    if isinstance(x,tuple) or isinstance(y,tuple):return exp(basic(y,"*",ln(x)))
    #复数幂
    else:
    #实数幂
        if x == 0:
            y=basic(y,"//",None) if isinstance(y,list) else y
            if y < 0:raise CalculateError("0的负数次幂为无定义极点喵,趋于∞喵")
            else:return zoom if y == 0 else 0
        if x == zoom:return zoom
        #0,1的幂
        if isinstance(y,list):
        #分式幂处理
            sor,dend=y;d=basic(y,"//",None);I=d//zoom;D=d%zoom
            A=basic(ipow(x,I),"*",exp(basic(D,"*",ln(x))))
            #初始化声明
            if x > 0:return A
            #正底数处理
            else:
            #负底数处理
                if dend%2:return -absolute(A) if sor%2 else absolute(A)
                else:return A
        else:
        #非分式幂处理
            if y%zoom == 0:return ipow(x,y//zoom)
            #整数幂
            else:
            #小数幂处理
                I=y//zoom;D=y%zoom
                return basic(ipow(x,I),"*",exp(basic(D,"*",ln(x))))

#---defblock---#

@Zoom
def absolute(x):
    """绝对值函数用于计算绝对值和模长喵"""
    if isinstance(x, list):
        x[0] = x[0] if x[0] >= 0 else -x[0]
        x[1] = x[1] if x[1] >= 0 else -x[1]
        return x
    #分式绝对值运算
    if isinstance(x,tuple):return exponent(ipow(x[0],2)+ipow(x[1],2),zoom//2)
    #复数模运算:(xr^2+xi^2)^(1/2)
    return(x if x >= 0 else -x)
    #实数绝对值运算

#---defblock---#

@Zoom
def gamma(x,o):
    """伽马函数用于计算(双)阶乘喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    if o == "!!":
    #双阶乘计算
        try:
            if x%zoom or x<0:raise ValueError
            x//=zoom;y=x
            if x == 0 or x == 1:return zoom
        except (ValueError, TypeError):raise CalculateError("双阶乘的输入必须正整数喵")
        for n in range(x-2,1,-2):y*=n
        return y*zoom

    if o=="!":
    #常规阶乘计算
        try:
        #人畜无害的正整数阶乘呀~
            if x%zoom or x<0:raise ValueError
            x//=zoom;y=x
            if x == 0:return zoom
            for n in range(x-1,1,-1):y*=n
            return y*zoom
        except (ValueError, TypeError):
        #g a m m a 函 数 Σ(っ °Д °;)っ
            gammaz=None
            #Γ(z+1)=(z)!,我们用gamma(z)表示(z)!
            if isinstance(x,list):x=basic(x,"//",None)
            #去分式
            r,i=(x if isinstance(x,tuple) else (x,0))
            if i == 0 and r % zoom == 0 and r < 0:raise CalculateError("负整数阶乘为无定义极点喵,趋于∞喵")
            N=max(10,int((t.precision+3)/2.73)+1)
            #Γ函数只对大数精确，故我们将较小的输入抬升N个数构成斯特林精度项(用Γ((z+1)+N)间接计算gamma(z))，若输入足够大则Stirling=0
            #N由精度决定:N=(p+3)/(2pi/ln10)≈(p+3)/2.73,向上取整,不足10时取10
            stirling=max(0,(N*zoom-r)//zoom)
            #斯特林精度项
            bernoulli=B2(int(3.14*N))
            #伯努利余项
            Z=(r+(stirling+1)*zoom,i)
            #gamma(z)不好直接处理,加入一个大的精度项实现近似处理Γ(z+(Stirling+1))=gamma(Z)
            LnZ=basic(
                      basic(
                            basic(
                                  basic( Z , "-" , zoom//2 ) , "*" , ln(Z) 
                                  ) , "-" , Z
                            ), "+" , (ln2()+ln(pi()))//2
                      )#我们用Lnx表示ln(x!)即ln(gamma(x))
            w=Z;squaZ=basic(Z,"*",Z)
            for k,b in enumerate(bernoulli):
                if k == 0:continue
                #跳过B_0
                Bn=basic(basic(b,"/",[(2*k)*(2*k-1),1]),"/",w)
                LnZ=basic(LnZ,"+",Bn)
                w=basic(w,"*",squaZ)
            #伯努利余项Bn=∑(B/Z^(2k+1)),k=0→n
            #LnZ=(Z-1/2)ln(Z)-Z+ln(2pi)/2+Bn
            gammaz=exp(LnZ)
            for n in range(stirling,0,-1):gammaz=basic(gammaz,"/",(r+n*zoom,i))
            #gamma(z)=gamma(Z)/Stirling!=gamma(Z)/Striling/Striling-1/...=Γ(z+1)
            #Stirling=0时gamma(Z)=gamma(z)
            return gammaz if isinstance(x,tuple) or isinstance(x,int) else gammaz[0]

#---defblock---#

@Zoom
def logarithm(o,x):
    """对数函数用于计算log(x)喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    lnx=ln(x)
    evaluation={
                "ln":lambda:lnx,
                "lg":lambda:basic(lnx,"/",ln10()),
                }#推导式
    return evaluation[o]()

#---defblock---#

@Zoom
def trigonometric(o,x):
    """三角函数用于计算sin(x)/cos(x)/tan(x)/cot(x)/sec(x)/csc(x)喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    sinx=None;cosx=None;sinz=None;cosz=None
    if not isinstance(x,tuple):
    #实数域三角函数
        tri=exp((0,x));sinx=tri[1];cosx=tri[0]
        #e^(ix)=cosx+isinx
    else:
    #复数域三角函数
        z=x;r,i=z
        sinz=basic(basic(exp((-i,r)),"-",exp((i,-r))),"/",(0,2*zoom))
        cosz=basic(basic(exp((-i,r)),"+",exp((i,-r))),"/",2*zoom)
        #sinz=(e^(-iz)-e^(iz))/(2i);cosz=(e^(-iz)+e^(iz))/2;z*i=(r,i)*i=(-i,r)复平面旋转
    evaluation={
                "sin":lambda:sinx if sinx != None else sinz,
                "cos":lambda:cosx if cosx != None else cosz,
                "tan":lambda:basic(sinx,"/",cosx) if sinx != None else basic(sinz,"/",cosz),
                "cot":lambda:basic(cosx,"/",sinx) if cosx != None else basic(cosz,"/",sinz),
                "sec":lambda:basic(zoom,"/",cosx) if cosx != None else basic(zoom,"/",cosz),
                "csc":lambda:basic(zoom,"/",sinx) if sinx != None else basic(zoom,"/",sinz)
                }#推导式
    return evaluation[o]()

#---defblock---#

@Zoom
def hyperbolic(o,x):
    """双曲函数用于计算sh(x)/ch(x)/th(x)喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    shx=None;chx=None;shz=None;chz=None
    if not isinstance(x,tuple):shx=(exp(x)-exp(-x))//2;chx=(exp(x)+exp(-x))//2
    #实数域双曲函数
    else:
    #复数域双曲函数
        shz=basic(basic(exp(x),"-",exp(basic(0,"-",x))),"/","2")
        chz=basic(basic(exp(x),"+",exp(basic(0,"-",x))),"/","2")

    evaluation={
                "sh":lambda:shx if shx != None else shz,"sinh":lambda:shx if shx != None else shz,
                "ch":lambda:chx if chx != None else chz,"cosh":lambda:chx if chx != None else chz,
                "th":lambda:basic(shx,"/",chx) if shx != None else basic(shz,"/",chz),
                "tanh":lambda:basic(shx,"/",chx) if chx != None else basic(shz,"/",chz)
                }#推导式
    return evaluation[o]()

#---defblock---#

@Zoom
def antrigonometric(o,x):
    """反三角函数用于计算arcsin(x)/arccos(x)/arctan(x)喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    if not isinstance(x,tuple):
        if absolute(x) == zoom and o in ("arcsin","asin"):return (pi()//2 if x > 0 else -pi()//2)
        if absolute(x) == zoom and o in ("arccos","acos"):return (0 if x > 0 else pi())
    #特殊值±1计算
    evaluation={
                "arcsin":lambda:arctan(basic(x,"/",exp(basic(ln(basic(zoom,"-",basic(x,"*",x))),"//","2")))),
                "asin":lambda:arctan(basic(x,"/",exp(basic(ln(basic(zoom,"-",basic(x,"*",x))),"//","2")))),
                "arccos":lambda:pi()//2-arctan(basic(x,"/",exp(basic(ln(basic(zoom,"-",basic(x,"*",x))),"//","2")))),
                "acos":lambda:pi()//2-arctan(basic(x,"/",exp(basic(ln(basic(zoom,"-",basic(x,"*",x))),"//","2")))),
                "arctan":lambda:arctan(x),"atan":lambda:arctan(x)
                }
    return evaluation[o]()

#---defblock---#

@Zoom
def anhyperbolic(o,x):
    """反双曲函数用于计算arsh(x)/arch(x)/arth(x)喵"""
    if isinstance(x,list):x=basic(x,"//",None)
    #去分式
    evaluation={
                "arsh":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"+",zoom),"^",[1,2]))),
                "ash":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"+",zoom),"^",[1,2]))),
                "arsinh":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"+",zoom),"^",[1,2]))),
                "arch":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"-",zoom),"^",[1,2]))),
                "ach":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"-",zoom),"^",[1,2]))),
                "arcosh":lambda:ln(basic(x,"+",basic(basic(basic(x,"*",x),"-",zoom),"^",[1,2]))),
                "arth":lambda:arth(x),"ath":lambda:arth(x),"artanh":lambda:arth(x)
                }#推导式
    return evaluation[o]()

#---defblock---#

Euler={};Ludolphine={};IIlog={};Xlog={}
#常数初始化缓存
def e():
    if t.P not in Euler:Euler[t.P]=exp(10**t.P)
    return Euler[t.P]
#泰勒展开:e=exp(1)=1+1/1!+1/2!+1/3!+...+1/n!+...
def pi():
    if t.P not in Ludolphine:Ludolphine[t.P]=16*arctan([1,5])-4*arctan([1,239])
    return Ludolphine[t.P]
#马青公式:pi=16*arctan(1/5)-4*arctan(1/239)
def ln2():
    if t.P not in IIlog:IIlog[t.P]=ln(2*10**t.P)
    return IIlog[t.P]
#莫比乌斯变换:lnx=2arth((x-1)/(x+1));ln2=2*arth(1/3)
def ln10():
    if t.P not in Xlog:Xlog[t.P]=ln(10*10**t.P)
    return Xlog[t.P]
#莫比乌斯变换:lnx=2arth((x-1)/(x+1));ln10=3ln2+ln(5/4)=3ln2+2*arth(1/9)

#---defblock---#

Bernoulli=[[1,1]]
#伯努利数列缓存
def B2(n):
    if n < len(Bernoulli):return Bernoulli
    #缓存命中
    else:
    #缓存未命中
        m=len(Bernoulli)
        for m in range(m,n+1):
        #加项
            sigma=[0,1]
            for i in range(1,m):
            #计算Σ
                b=Bernoulli[i];C=1
                for j in range(2*i):C=C*(2*m+1-j)//(j+1)
                #计算组合数
                sigma=basic(sigma,"+",basic([C,1],"*",b))
            
            B_2m=basic([1,2*m+1],"*",basic([2*m-1,2],"-",sigma))
            Bernoulli.append(B_2m)
        return Bernoulli
#伯努利数列:[B_0,B_2,...,B_2n],B_2n=[1/(2n+1)][(2n+1)/2-Σi(1→n-1):(C(2n+1,2i)*B_2i)]