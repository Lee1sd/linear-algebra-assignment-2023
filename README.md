## 3D Transformation with Linear Algebra (선형대수 프로젝트)
이 프로젝트는 2023년 2학기 선형대수 과제입니다.</br>
파이썬으로 행렬 연산(이동, 확대/축소, 회전, 기울이기 등)을 활용하여 카메라를 구현했습니다. 

## 주요 기능
-  **Scaling (확대/축소)**  
-  **Rotation (회전)** - X, Y, Z축 기준  
-  **Translation (이동)**  
-  **Shearing (전단)**

  ## 주요 코드
- **3D 좌표계 생성**</br>
fig = plt.figure()</br>
ax = fig.add_subplot(111, projection='3d')

- **스케일링 (Scaling)**</br>
def TscaleAll(s, Array_n):</br>
    T = np.array([[s,0,0,0],
                  [0,s,0,0],
                  [0,0,s,0],
                  [0,0,0,1]])</br>
    AT = T @ Array_n.T
    return AT[:-1,:].T

- **회전 (Rotation, Z축)**</br>
def Trz(theta, Array_n):</br>
    c, s = np.cos(theta), np.sin(theta)</br>
    T = np.array([[c,-s,0,0],
                  [s, c,0,0],
                  [0, 0,1,0],
                  [0, 0,0,1]])</br>
    AT = T @ Array_n.T</br>
    return AT[:-1,:].T

- **평행 이동 (Translation)**</br>
def Ttr(tx, ty, tz, Array_n):</br>
    T = np.array([[1,0,0,tx],
                  [0,1,0,ty],
                  [0,0,1,tz],
                  [0,0,0,1]])
    AT = T @ Array_n.T</br>
    return AT[:-1,:].T

## 실행결과 ##


https://github.com/user-attachments/assets/bd8f9b94-933c-4c22-8b5a-b48846d4dfad


