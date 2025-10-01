
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.collections import PolyCollection
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


import numpy as np
import string
import turtle as t

# 3D figure 
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d') # Axe3D object
axisR = 20 # range of axis
xrange=[-axisR, axisR]
yrange=[-axisR, axisR]
zrange=[-axisR, axisR]
ax.set_xlim(xrange)
ax.set_ylim(yrange)
ax.set_zlim(zrange)
ax.set_xlabel("X Axis Label")
ax.set_ylabel("Y Axis Label")
ax.set_zlabel("Z Axis Label") 

# define functions 
# function: make Anew from A; 
def ArrayNew(Array):
    Array_n = np.zeros((Array.shape[0],Array.shape[1]+1))
    AT_n=np.zeros((Array.shape[0],Array.shape[1]))
    Ac_n=np.ones((1,Array.shape[0]))
    Array_n[:,:-1]=Array
    Array_n[:,-1]=Ac_n
    return Array_n

# overall scaling transformation matrix: Array_n(before transformation) -> ArrayT (after transformation)
# T_s: transformation matrix with sx, sy, and sz as scaling factors in x, y, and z directions
def Tscale(sx,sy,sz, Array_n):
    T_s = np.array([[sx, 0, 0, 0], [0, sy, 0, 0], [0, 0, sz, 0], [0, 0, 0, 1]])
    AT_s = T_s @ Array_n.T
    ArrayT=AT_s[:-1,:].T
    return ArrayT

# scaling transformation: Array_n(before transformation) -> ArrayT (after transformation)
# T_sall: transformation matrix with sall as a scaling factor in x, y, and z directions
def TscaleAll(sall, Array_n):
    T_sall = np.array([[sall, 0, 0, 0], [0, sall, 0, 0], [0, 0, sall, 0], [0, 0, 0, 1]])
    AT_s = T_sall @ Array_n.T
    ArrayT=AT_s[:-1,:].T
    return ArrayT

# rotation transformation: Array_n(before transformation) -> ATr (after transformation)
# T_rx: rotation in x
def Trx(theta,Attay_n): 
    theta=np.pi*2/3
    cs=np.cos(theta)
    ss=np.sin(theta)
    T_rx = np.array([[1, 0, 0, 0],[0, cs, ss, 0], [0, -ss, cs, 0], [0, 0, 0, 1]])
    AT_r = T_rx @ Attay_n.T
    ATr=AT_r[:-1,:].T
    return ATr

# rotation transformation: Array_n(before transformation) -> ATr (after transformation)
# T_rx: rotation in y
def Try(theta,Attay_n):
    theta=np.pi*2/3
    cs=np.cos(theta)
    ss=np.sin(theta)    
    T_ry = np.array([[cs, 0 -ss, 0], [0, 1, 0, 0], [ss, 0, cs, 0], [0, 0, 0, 1]])
    AT_r = T_ry @ Attay_n.T
    ATr=AT_r[:-1,:].T
    return ATr

# rotation transformation: Array_n(before transformation) -> ATr (after transformation)
# T_rx: rotation in z
def Trz(theta,Attay_n):
    theta=np.pi*2/3
    cs=np.cos(theta)
    ss=np.sin(theta)
    T_rz = np.array([[cs, ss, 0, 0], [-ss, cs, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])    
    AT_r = T_rz @ Attay_n.T
    ATr=AT_r[:-1,:].T
    return ATr

# translation transformation: Array_n(before transformation) -> ATtr (after transformation)
# tx, ty, and tz in x, y, and z direction
def Ttr(tx,ty,tz, Array_n):
    T_tr = np.array([[1, 0, 0, tx],[0, 1, 0, ty],[0, 0, 1, tz],[0,0,0,1]])
    AT_tr = T_tr @ Array_n.T
    ATtr = AT_tr[:-1,:].T
    return ATtr

# shearing transformation: Array_n(before transformation) -> ATsh (after transformation)
# T_sh: shearing in b,c,d,f,g,i
def Tsh(b,c,d,f,g,i,Attay_n): 
    T_sh = np.array([[1, d, g, 0], [b, 1, i, 0], [c, f, 1, 0], [0, 0, 0, 1]])    
    AT_sh = T_sh @ Attay_n.T
    ATsh=AT_sh[:-1,:].T
    return ATsh

# points of A rectangle of a hexahedron
def sixSideA(x,y,z):
    # points a, b and, c
    a1, a2, a3, a4, a5 = (0,0,z), (x,0,z), (x,y,z), (0,y,z), (0,0,z)
    A = np.array([a1, a2, a3, a4, a5])
    return A

# points of B rectangle of a hexahedron
def sixSideB(x,y,z):
    # points a, b and, c
    b1, b2, b3, b4, b5 = (0,0,0), (x,0,0), (x,y,0), (0,y,0), (0,0,0)
    B = np.array([b1, b2, b3, b4, b5])
    return B

# points of C rectangle of a hexahedron
def sixSideC(x,y,z):
    # points a, b and, c
    c1, c2, c3, c4, c5 = (0,0,z), (x,0,z), (x,0,0), (0,0,0), (0,0,z)
    C = np.array([c1, c2, c3, c4, c5])
    return C

# points of D rectangle of a hexahedron
def sixSideD(x,y,z):
    # points a, b and, c
    d1, d2, d3, d4, d5 = (x,y,z), (0,y,z), (0,y,0), (x,y,0), (x,y,z)
    D = np.array([d1, d2, d3, d4, d5])
    return D

# plotting a hexahedron with A,B,C,D
def plotting(A,B,C,D, c,a,m):
    ax.plot(A[:,0], A[:,1], A[:,2], color=c, alpha=a, marker=m)
    ax.plot(B[:,0], B[:,1], B[:,2], color=c, alpha=a, marker=m)
    ax.plot(C[:,0], C[:,1], C[:,2], color=c, alpha=a, marker=m)
    ax.plot(D[:,0], D[:,1], D[:,2], color=c, alpha=a, marker=m)
    

# make a hexahedron with A, B, C, D for x=1, y=2, z=3
A=sixSideA(2,3,6)
B=sixSideB(2,3,6)
C=sixSideC(2,3,6)
D=sixSideD(2,3,6)


# make points for transformation
Anew=ArrayNew(A)
Bnew=ArrayNew(B)
Cnew=ArrayNew(C)
Dnew=ArrayNew(D)

# transformation: for example a translation with 3 in x direction
AT=Ttr(4,4,3, Anew)
BT=Ttr(4,4,3, Bnew)
CT=Ttr(4,4,3, Cnew)
DT=Ttr(4,4,3, Dnew)  #이거 조정해도 달라지는 거 없음

# translation and scaling
AT=Ttr(1,0,-3, Anew) #위치 이동
BT=Ttr(1,0,-3, Bnew)
CT=Ttr(1,0,-3, Cnew)
DT=Ttr(1,0,-3, Dnew)
Anew=ArrayNew(AT)
Bnew=ArrayNew(BT)
Cnew=ArrayNew(CT)
Dnew=ArrayNew(DT)
AT=TscaleAll(6, Anew) # 크기 조절
BT=TscaleAll(6, Bnew)
CT=TscaleAll(6, Cnew)
DT=TscaleAll(6, Dnew)


#plotting
plotting(AT,BT,CT,DT, 'k',0.6,'')

# 새로운 색깔의 정육면체 만들기
E=sixSideA(-2,2,-6)  # 예시로 E 정육면체를 만듭니다.
F=sixSideB(-2,2,-6)
G=sixSideC(-2,2,-6)
H=sixSideD(-2,2,-6)

# 새로운 정육면체를 변환하기
Enew=ArrayNew(E)
Fnew=ArrayNew(F)
Gnew=ArrayNew(G)
Hnew=ArrayNew(H)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
ET=Ttr(6,15,17, Enew)
FT=Ttr(6,15,17, Fnew)
GT=Ttr(6,15,17, Gnew)
HT=Ttr(6,15,17, Hnew)
Enew=ArrayNew(ET)
Fnew=ArrayNew(FT)
Gnew=ArrayNew(GT)
Hnew=ArrayNew(HT)
ET=TscaleAll(1, Enew)
FT=TscaleAll(1, Fnew)
GT=TscaleAll(1, Gnew)
HT=TscaleAll(1, Hnew)

# 다른 색깔의 정육면체를 추가하여 plotting 함수 호출

plotting(ET,FT,GT,HT, 'k', 0.6, '')  # 후레시


# 새로운 색깔의 정육면체 만들기
EE=sixSideA(-2,4,-7)  # 예시로 E 정육면체를 만듭니다.
FF=sixSideB(-2,4,-7)
GG=sixSideC(-2,4,-7)
HH=sixSideD(-2,4,-7)

# 새로운 정육면체를 변환하기
EEnew=ArrayNew(EE)
FFnew=ArrayNew(FF)
GGnew=ArrayNew(GG)
HHnew=ArrayNew(HH)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EET=Ttr(3,2.6,1, EEnew)
FFT=Ttr(3,2.6,1, FFnew)
GGT=Ttr(3,2.6,1, GGnew)
HHT=Ttr(3,2.6,1, HHnew)
EEnew=ArrayNew(EET)
FFnew=ArrayNew(FFT)
GGnew=ArrayNew(GGT)
HHnew=ArrayNew(HHT)
EET=TscaleAll(2, EEnew)
FFT=TscaleAll(2, FFnew)
GGT=TscaleAll(2, GGnew)
HHT=TscaleAll(2, HHnew)

plotting(EET,FFT,GGT,HHT, 'k', 0.6, '')  # 카메라 렌즈 첫번째

a=sixSideA(-2,3,-5.6)  # 예시로 E 정육면체를 만듭니다.
b=sixSideB(-2,3,-5.6)
c=sixSideC(-2,3,-5.6)
d=sixSideD(-2,3,-5.6)

# 새로운 정육면체를 변환하기
anew=ArrayNew(a)
bnew=ArrayNew(b)
cnew=ArrayNew(c)
dnew=ArrayNew(d)

#렌즈 두번째
'''aT=Ttr(3,3.1,0.4, anew)
bT=Ttr(3,3.1,0.4, bnew)
cT=Ttr(3,3.1,0.4, cnew)
dT=Ttr(3,3.1,0.4, dnew)'''

aT=Ttr(1,3.1,0.4, anew)
bT=Ttr(1,3.1,0.4, bnew)
cT=Ttr(1,3.1,0.4, cnew)
dT=Ttr(1,3.1,0.4, dnew) #렌즈 나올때
anew=ArrayNew(aT)
bnew=ArrayNew(bT)
cnew=ArrayNew(cT)
dnew=ArrayNew(dT)
aT=TscaleAll(2, anew)
bT=TscaleAll(2, bnew)
cT=TscaleAll(2, cnew)
dT=TscaleAll(2, dnew)

plotting(aT,bT,cT,dT, 'k', 0.6, '')  # 카메라 렌즈 두번째


# 카메라 렌즈 마지막
e=sixSideA(-2,2.4,-4)
f=sixSideB(-2,2.4,-4)
g=sixSideC(-2,2.4,-4)
h=sixSideD(-2,2.4,-4)

enew=ArrayNew(e)
fnew=ArrayNew(f)
gnew=ArrayNew(g)
hnew=ArrayNew(h)

'''eT=Ttr(3,3.5,-0.4, enew)
fT=Ttr(3,3.5,-0.4, fnew)
gT=Ttr(3,3.5,-0.4, gnew)
hT=Ttr(3,3.5,-0.4, hnew)'''

eT=Ttr(-1,3.5,-0.4, enew)
fT=Ttr(-1,3.5,-0.4, fnew)
gT=Ttr(-1,3.5,-0.4, gnew)
hT=Ttr(-1,3.5,-0.4, hnew)
'''
eT=Ttr(1,3.5,-0.4, enew)
fT=Ttr(1,3.5,-0.4, fnew)
gT=Ttr(1,3.5,-0.4, gnew)
hT=Ttr(1,3.5,-0.4, hnew) #렌즈 나올 때'''

enew=ArrayNew(eT)
fnew=ArrayNew(fT)
gnew=ArrayNew(gT)
hnew=ArrayNew(hT)
eT=TscaleAll(2, enew)
fT=TscaleAll(2, fnew)
gT=TscaleAll(2, gnew)
hT=TscaleAll(2, hnew)

plotting(eT,fT,gT,hT, 'k', 0.6, '')  # 카메라 렌즈 마지막

#버튼
Ee=sixSideA(-2,5,-3)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(-2,5,-3)
Gg=sixSideC(-2,5,-3)
Hh=sixSideD(-2,5,-3)
'''
Ee=sixSideA(-2,5,1)  # 눌렀을때
Ff=sixSideB(-2,5,1)
Gg=sixSideC(-2,5,1)
Hh=sixSideD(-2,5,1)'''

# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)


EeT=Ttr(10,1,21, Eenew)
FfT=Ttr(10,1,21, Ffnew)
GgT=Ttr(10,1,21, Ggnew)
HhT=Ttr(10,1,21, Hhnew)
'''
EeT=Ttr(10,1,18, Eenew)
FfT=Ttr(10,1,18, Ffnew)
GgT=Ttr(10,1,18, Ggnew)
HhT=Ttr(10,1,18, Hhnew) #버튼 눌렀을 때'''

Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

plotting(EeT,FfT,GgT,HhT, 'r', 0.6, '')  # 새로운 정육면체 버튼

#
Ee=sixSideA(-1,1,-3)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(-1,1,-3)
Gg=sixSideC(-1,1,-3)
Hh=sixSideD(-1,1,-3)


# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeT=Ttr(6,1,-12, Eenew)
FfT=Ttr(6,1,-12, Ffnew)
GgT=Ttr(6,1,-12, Ggnew)
HhT=Ttr(6,1,-12, Hhnew)

Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

plotting(EeT,FfT,GgT,HhT, 'r', 0.6, '')

#---

Ee=sixSideA(-2,11,-1)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(-2,11,-1)
Gg=sixSideC(-2,11,-1)
Hh=sixSideD(-2,11,-1)

# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeT=Ttr(14,4,19, Eenew)
FfT=Ttr(14,4,19, Ffnew)
GgT=Ttr(14,4,19, Ggnew)
HhT=Ttr(14,4,19, Hhnew)
Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

eE=sixSideA(-1,2,-2)  # 예시로 E 정육면체를 만듭니다.
fF=sixSideB(-1,2,-2)
gG=sixSideC(-1,2,-2)
hH=sixSideD(-1,2,-2)

# 새로운 정육면체를 변환하기
eEnew=ArrayNew(eE)
fFnew=ArrayNew(fF)
gGnew=ArrayNew(gG)
hHnew=ArrayNew(hH)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
eET=Ttr(6,1,16, eEnew)
fFT=Ttr(6,1,16, fFnew)
gGT=Ttr(6,1,16, gGnew)
hHT=Ttr(6,1,16, hHnew)
eEnew=ArrayNew(eET)
fFnew=ArrayNew(fFT)
gGnew=ArrayNew(gGT)
hHnew=ArrayNew(hHT)
eET=TscaleAll(1, eEnew)
fFT=TscaleAll(1, fFnew)
gGT=TscaleAll(1, gGnew)
hHT=TscaleAll(1, hHnew)

# 다른 색깔의 정육면체를 추가하여 plotting 함수 호출

plotting(eET,fFT,gGT,hHT, 'k', 0.6, '')

#배터리
Eee=sixSideA(1,12,-31)  # 예시로 E 정육면체를 만듭니다.
Fff=sixSideB(1,12,-31)
Ggg=sixSideC(1,12,-31)
Hhh=sixSideD(1,12,-31)

# 새로운 정육면체를 변환하기
Eeenew=ArrayNew(Eee)
Fffnew=ArrayNew(Fff)
Gggnew=ArrayNew(Ggg)
Hhhnew=ArrayNew(Hhh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeeT=Ttr(17,2,13, Eeenew)
FffT=Ttr(17,2,13, Fffnew)
GggT=Ttr(17,2,13, Gggnew)
HhhT=Ttr(17,2,13, Hhhnew)
Eeenew=ArrayNew(EeeT)
Fffnew=ArrayNew(FffT)
Gggnew=ArrayNew(GggT)
Hhhnew=ArrayNew(HhhT)
EeeT=TscaleAll(1, Eeenew)
FffT=TscaleAll(1, Fffnew)
GggT=TscaleAll(1, Gggnew)
HhhT=TscaleAll(1, Hhhnew)

plotting(EeeT,FffT,GggT,HhhT, 'k', 0.6, 'v')

b = 0 # 기울기 변화가 없도록 설정
c = 0  #위 아래로 움직임
d = 1  # z 축 주변으로 기울이는 정도를 조절 #1

# 기울이는 변환 행렬 생성
T_sh_below = np.array([[1.5, 0, 0.4, 0], [b, 1, 0, 0], [c, 0, 1, 0], [0, 0, 0, 1]])

# 정육면체에 아래 방향으로 기울이는 변환 적용
Eee_sh = T_sh_below @ Eeenew.T
Eee_sh = Eee_sh[:-1, :].T

Fff_sh = T_sh_below @ Fffnew.T
Fff_sh = Fff_sh[:-1, :].T

Ggg_sh = T_sh_below @ Gggnew.T
Ggg_sh = Ggg_sh[:-1, :].T

Hhh_sh = T_sh_below @ Hhhnew.T
Hhh_sh = Hhh_sh[:-1, :].T

# 변환된 정육면체를 플로팅
plotting(Eee_sh, Fff_sh, Ggg_sh, Hhh_sh, 'k', 0.6, '')


Ee=sixSideA(-2,11,-1)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(-2,11,-1)
Gg=sixSideC(-2,11,-1)
Hh=sixSideD(-2,11,-1)

# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeT=Ttr(14,4,19, Eenew)
FfT=Ttr(14,4,19, Ffnew)
GgT=Ttr(14,4,19, Ggnew)
HhT=Ttr(14,4,19, Hhnew)
Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

# 다른 색깔의 정육면체를 추가하여 plotting 함수 호출

plotting(EeT,FfT,GgT,HhT, 'k', 0.6, '')  # 새로운 정육면체

Ee=sixSideA(-2,11,-1)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(-2,11,-1)
Gg=sixSideC(-2,11,-1)
Hh=sixSideD(-2,11,-1)

# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeT=Ttr(14,4,19, Eenew)
FfT=Ttr(14,4,19, Ffnew)
GgT=Ttr(14,4,19, Ggnew)
HhT=Ttr(14,4,19, Hhnew)
Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

# 다른 색깔의 정육면체를 추가하여 plotting 함수 호출

plotting(EeT,FfT,GgT,HhT, 'k', 0.6, '')  # 새로운 정육면체
'''
#-- 불빛1
Ee=sixSideA(11,2,-1)  # 예시로 E 정육면체를 만듭니다.
Ff=sixSideB(11,2,-1)
Gg=sixSideC(11,2,-1)
Hh=sixSideD(11,2,-1)

# 새로운 정육면체를 변환하기
Eenew=ArrayNew(Ee)
Ffnew=ArrayNew(Ff)
Ggnew=ArrayNew(Gg)
Hhnew=ArrayNew(Hh)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
EeT=Ttr(-10,15,19, Eenew)
FfT=Ttr(-10,15,19, Ffnew)
GgT=Ttr(-10,15,19, Ggnew)
HhT=Ttr(-10,15,19, Hhnew)
Eenew=ArrayNew(EeT)
Ffnew=ArrayNew(FfT)
Ggnew=ArrayNew(GgT)
Hhnew=ArrayNew(HhT)
EeT=TscaleAll(1, Eenew)
FfT=TscaleAll(1, Ffnew)
GgT=TscaleAll(1, Ggnew)
HhT=TscaleAll(1, Hhnew)

# 다른 색깔의 정육면체를 추가하여 plotting 함수 호출

# 아래 방향으로 기울이는 변환 행렬
b = 0  # 기울기 변화가 없도록 설정
c = -1  # 기울기 변화가 없도록 설정
d = 0  # z 축 주변으로 기울이는 정도를 조절

# 기울이는 변환 행렬 생성
T_sh_below = np.array([[1, d, 0, 0], [b, 1, 0, 0], [c, 0, 1, 0], [0, 0, 0, 1]])

# 정육면체에 아래 방향으로 기울이는 변환 적용
Ee_sh = T_sh_below @ Eenew.T
Ee_sh = Ee_sh[:-1, :].T

Ff_sh = T_sh_below @ Ffnew.T
Ff_sh = Ff_sh[:-1, :].T

Gg_sh = T_sh_below @ Ggnew.T
Gg_sh = Gg_sh[:-1, :].T

Hh_sh = T_sh_below @ Hhnew.T
Hh_sh = Hh_sh[:-1, :].T

# 변환된 정육면체를 플로팅
plotting(Ee_sh, Ff_sh, Gg_sh, Hh_sh, 'y', 0.6, '')


#불빛2
e1=sixSideA(11,2,-1)  # 예시로 E 정육면체를 만듭니다.
f1=sixSideB(11,2,-1)
g1=sixSideC(11,2,-1)
h1=sixSideD(11,2,-1)

# 새로운 정육면체를 변환하기
e1new=ArrayNew(e1)
f1new=ArrayNew(Ff)
g1new=ArrayNew(g1)
h1new=ArrayNew(h1)

# 예를 들어, 새로운 정육면체를 이동하고 확대하는 변환을 수행합니다.
e1T=Ttr(-10,15,10, e1new)
f1T=Ttr(-10,15,10, f1new)
g1T=Ttr(-10,15,10, g1new)
h1T=Ttr(-10,15,10, h1new)
e1new=ArrayNew(e1T)
f1new=ArrayNew(f1T)
g1new=ArrayNew(g1T)
h1new=ArrayNew(h1T)
e1T=TscaleAll(1, e1new)
f1T=TscaleAll(1, f1new)
g1T=TscaleAll(1, g1new)
h1T=TscaleAll(1, h1new)

b = 0  # 기울기 변화가 없도록 설정
c = 1  # 기울기 변화가 없도록 설정
d = 0  # z 축 주변으로 기울이는 정도를 조절

# 기울이는 변환 행렬 생성
T_sh_below = np.array([[1, d, 0, 0], [b, 1, 0, 0], [c, 0, 1, 0], [0, 0, 0, 1]])

# 정육면체에 아래 방향으로 기울이는 변환 적용
e1_sh = T_sh_below @ e1new.T
e1_sh = e1_sh[:-1, :].T

f1_sh = T_sh_below @ f1new.T
f1_sh = f1_sh[:-1, :].T

g1_sh = T_sh_below @ g1new.T
g1_sh = g1_sh[:-1, :].T

h1_sh = T_sh_below @ h1new.T
h1_sh = h1_sh[:-1, :].T

# 변환된 정육면체를 플로팅
plotting(e1_sh, f1_sh, g1_sh, h1_sh, 'y', 0.6, '')
'''
plt.show()