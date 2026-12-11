---
layout: thtt_article
title: "Bàn luận về cách giải đề thi tuyển sinh đại học môn Toán khối A năm 2003"
slug: "06-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2003"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Anh Dũng, Đặng Thanh Hải"
issue: 313
month: "07"
year: 2003
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/313/06-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-nam-2003/
---

**Câu I.** *Cho hàm số: $y = \dfrac{mx^2 + x + m}{x - 1} \ (1)$, $m$ là tham số.*
1. *Khảo sát sự biến thiên và vẽ đồ thị hàm số $(1)$ khi $m = -1$.*
2. *Tìm $m$ để đồ thị hàm số $(1)$ cắt trục hoành tại 2 điểm phân biệt và 2 điểm đó có hoành độ dương.*

**Lời giải.**
1. Bạn đọc tự giải.
2. Xét PT $y = 0$ hay $f(x) = mx^2 + x + m = 0$ với $x \ne 1$.

   Đồ thị cắt trục hoành tại 2 điểm phân biệt với hoành độ dương $\iff$ PT $f(x) = 0$ có 2 nghiệm dương phân biệt khác $1$:
   $$\iff \begin{cases} \Delta = 1 - 4m^2 > 0 \\ f(1) = 2m + 1 \ne 0 \\ S = -\dfrac{1}{m} > 0,\ m \ne 0 \\ P = 1 > 0 \end{cases} \iff -\frac{1}{2} < m < 0.$$

**Bài luyện tập 1.** Cho hàm số $y = x^3 - (3m + 4)x^2 + (2m + 1)x + m + 2$. Tìm $m$ để đồ thị hàm số cắt trục hoành tại 3 điểm phân biệt có hoành độ lớn hơn $-1$.

*HD:* Xét PT $y = 0 \iff (x - 1)[x^2 - (3m + 3)x - m - 2] = 0 \Rightarrow$ xét nghiệm của PT $f(x) = x^2 - 3(m + 1)x - m - 2 = 0$.

**Câu II.1.** *Giải phương trình:*
$$\cot x - 1 = \frac{\cos 2x}{1 + \tan x} + \sin^2 x - \frac{1}{2}\sin 2x \qquad (1)$$

**Lời giải.**
ĐK: $\begin{cases} \sin x \ne 0 \\ \cos x \ne 0 \\ \tan x \ne -1 \end{cases} \iff \begin{cases} x \ne k\pi \\ x \ne \dfrac{\pi}{2} + k\pi \\ x \ne -\dfrac{\pi}{4} + k\pi \end{cases} \ (k \in \mathbb{Z})$.

Khi đó PT $(1) \iff \dfrac{\cos x - \sin x}{\sin x} = \dfrac{\cos 2x \cdot \cos x}{\cos x + \sin x} + \sin x(\sin x - \cos x)$
$$\iff (\cos x - \sin x)\left(\frac{1}{\sin x} - \cos x + \sin x\right) = 0 \iff \left[\begin{array}{l} \cos x - \sin x = 0 \quad (2) \\ \dfrac{1}{\sin x} - \cos x + \sin x = 0 \quad (3) \end{array}\right.$$
- Ta có $(2) \iff \tan x = 1 \iff x = \dfrac{\pi}{4} + k\pi \ (k \in \mathbb{Z})$.
- Ta có $(3) \iff 1 + \sin^2 x - \sin x \cos x = 0$. PT bậc 2 đối với $\sin x$ vô nghiệm.

Vậy PT $(1)$ có nghiệm: $x = \dfrac{\pi}{4} + k\pi \ (k \in \mathbb{Z})$.

**Câu II.2.** *Giải hệ PT:*
$$\begin{cases} x - \dfrac{1}{x} = y - \dfrac{1}{y} & (1) \\ 2y = x^3 + 1 & (2) \end{cases}$$

**Lời giải.** ĐK: $xy \ne 0$. Biến đổi PT $(1)$ được $(x - y)(xy + 1) = 0$.
- **TH1:** $x = y$. Thay vào PT $(2)$ được $x^3 - 2x + 1 = 0 \iff (x - 1)(x^2 + x - 1) = 0$. Từ đó ta được nghiệm:
  $$\left[\begin{array}{l} x = y = 1 \\ x = y = \dfrac{-1 \pm \sqrt{5}}{2}. \end{array}\right.$$
- **TH2:** $xy + 1 = 0 \Rightarrow y = -\dfrac{1}{x}$. Thay vào PT $(2)$ được $x^4 + x + 2 = 0$. PT này vô nghiệm vì
  $$x^4 + x + 2 = \left(x^2 - \frac{1}{2}\right)^2 + \left(x + \frac{1}{2}\right)^2 + \frac{3}{2} > 0$$
  hoặc $x^4 + x + 2 = (x^2 - 1)^2 + x^2 + \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$.

*Lưu ý.* Học sinh dễ mắc sai lầm như sau: Với $f(t) = t - \dfrac{1}{t}$, ta có $f'(t) = 1 + \dfrac{1}{t^2} > 0 \Rightarrow$ hàm số $f(t)$ đồng biến. Do đó từ PT $x - \dfrac{1}{x} = y - \dfrac{1}{y} \Rightarrow f(x) = f(y) \Rightarrow x = y$ (!). Thực ra hàm số $f(t) = t - \dfrac{1}{t}$ đồng biến trên $(-\infty, 0)$ và trên $(0, +\infty)$. Nói cách khác PT $t - \dfrac{1}{t} = a \iff t^2 - at - 1 = 0$ luôn có 2 nghiệm phân biệt.

**Bài luyện tập 2.** Giải hệ $\begin{cases} x - y = \sin x - \sin y \\ \cos 2x - 3\sin y + 1 = 0. \end{cases}$

*HD:* Xét chiều biến thiên của hàm $f(t) = t - \sin t$.

**Bài luyện tập 3.** Giải hệ $\begin{cases} x^2 - 2x = y^2 - 2y \\ 4^x + 2^y = 5. \end{cases}$

*HD:* Từ PT đầu ta có $(x - y)(x + y - 2) = 0$.

**Câu IV.1.** *Tìm hệ số của số hạng chứa $x^8$ trong khai triển nhị thức Niutơn của $\left(\dfrac{1}{x^3} + \sqrt{x^5}\right)^n$, biết rằng $C_{n+4}^{n+1} - C_{n+3}^n = 7(n + 3)$ ($n$ là số nguyên dương, $x > 0$, $C_n^k$ là tổ hợp chập $k$ của $n$ phần tử).*

**Lời giải.** Hệ thức trong giả thiết tương đương với:
$$\frac{(n+4)!}{(n+1)!\,3!} - \frac{(n+3)!}{n!\,3!} = 7(n+3)$$
$$(n+4)(n+2) - (n+2)(n+1) = 42 \iff 3n + 6 = 42 \iff n = 12.$$
Khai triển $\left(\dfrac{1}{x^3} + \sqrt{x^5}\right)^{12}$, ta được một tổng gồm các số hạng có dạng:
$$C_{12}^k \left(\frac{1}{x^3}\right)^{12-k} \cdot \left(\sqrt{x^5}\right)^k = C_{12}^k x^{\frac{11k - 72}{2}} \quad \text{với } 0 \le k \le 12.$$
Số hạng chứa $x^8$ ứng với $\dfrac{11k - 72}{2} = 8 \Rightarrow k = 8$. Vậy hệ số của $x^8$ là $C_{12}^8 = 495$.

*Cách khác:* $\left(\dfrac{1}{x^3} + \sqrt{x^5}\right)^{12} = \dfrac{(1 + x^{11/2})^{12}}{x^{36}}$, rồi tính $a_k = C_{12}^k x^{\frac{11k}{2} - 36}$.

**Bài luyện tập 4.** Hãy xác định số hạng không chứa $x$ trong khai triển $(x\sqrt[3]{x} + x^{-28/15})^n$ biết rằng $C_n^n + C_n^{n-1} + C_n^{n-2} = 79$ ($x > 0$).

**Câu IV.2.** *Tính tích phân:*
$$I = \int_{\sqrt{5}}^{2\sqrt{3}} \frac{dx}{x\sqrt{x^2 + 4}}.$$

**Lời giải.**

*Cách 1.* Đặt $t = \sqrt{x^2 + 4}$, ta được $x^2 = t^2 - 4$; $x\,dx = t\,dt$; với $x = \sqrt{5} \Rightarrow t = 3$; với $x = 2\sqrt{3} \Rightarrow t = 4$. Từ đó:
$$I = \int_{\sqrt{5}}^{2\sqrt{3}} \frac{x\,dx}{x^2\sqrt{x^2 + 4}} = \int_3^4 \frac{dt}{t^2 - 4} = \frac{1}{4}\int_3^4 \left(\frac{1}{t - 2} - \frac{1}{t + 2}\right) dt = \left.\frac{1}{4}\ln\left|\frac{t - 2}{t + 2}\right|\right|_3^4 = \frac{1}{4}\ln\frac{5}{3}.$$

*Cách 2.* Đặt $x = \dfrac{1}{t} \Rightarrow dx = -\dfrac{dt}{t^2}$. Ta có:
$$I = -\int_{1/\sqrt{5}}^{1/(2\sqrt{3})} \frac{dt}{\sqrt{4t^2 + 1}} = -\frac{1}{2}\int_{1/\sqrt{5}}^{1/(2\sqrt{3})} \frac{d(2t)}{\sqrt{(2t)^2 + 1}} = \left.-\frac{1}{2}\ln\left|2t + \sqrt{4t^2 + 1}\right|\right|_{1/\sqrt{5}}^{1/(2\sqrt{3})} = \frac{1}{2}\ln\frac{\sqrt{5}}{\sqrt{3}} = \frac{1}{4}\ln\frac{5}{3}.$$

*Cách 3.* Đặt $x = 2\tan t \Rightarrow dx = \dfrac{2\,dt}{\cos^2 t}$ $\left(0 < t < \dfrac{\pi}{2}\right)$. Với $x = 2\sqrt{3} \iff t = \dfrac{\pi}{3}$, $x = \sqrt{5} \iff \tan \alpha = \dfrac{\sqrt{5}}{2}$. Ta có:
$$I = \frac{1}{2}\int_{\alpha}^{\pi/3} \frac{dt}{\sin t} = \left.\frac{1}{2}\ln\left|\tan\frac{t}{2}\right|\right|_{\alpha}^{\pi/3}.$$
Tính $\tan\dfrac{\alpha}{2} = \dfrac{1 - \cos\alpha}{1 + \cos\alpha} = \dfrac{1}{5}$ *(hoặc $\tan\dfrac{\alpha}{2} = \dfrac{\sin\alpha}{1+\cos\alpha} = \dfrac{\sqrt{5}}{5}$)*, suy ra $I = \dfrac{1}{4}\ln\dfrac{5}{3}$.

*Lưu ý.* Giả sử cần tính $\int_{x_0}^{x_1} f(x)\,dx$:
1. Nếu $f(x) = x\sqrt{ax^2 + b}$ hoặc $f(x) = \dfrac{\sqrt{ax^2 + b}}{x}$ thì có thể dùng phép đổi biến $t = \sqrt{ax^2 + b}$.
2. Nếu $f(x) = \dfrac{1}{(mx + n)\sqrt{ax^2 + bx + c}}$ thì có thể dùng phép đổi biến $mx + n = \dfrac{1}{t}$.

**Bài luyện tập 5.** Tính:
a) $I = \displaystyle\int_1^{\sqrt{3}} \dfrac{\sqrt{4 - x^2}}{x}\,dx$ \qquad b) $I = \displaystyle\int_0^1 \dfrac{dx}{(x + 1)\sqrt{x^2 + x + 1}}$.

*(Kì sau đăng tiếp)*
