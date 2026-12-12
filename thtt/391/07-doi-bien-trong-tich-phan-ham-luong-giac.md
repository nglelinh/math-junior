---
layout: thtt_article
title: "Đổi biến trong tích phân hàm lượng giác"
slug: "07-doi-bien-trong-tich-phan-ham-luong-giac"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Đặng Thanh Hải – Trần Tuyết Thanh (GV Học viện PKKQ, Sơn Tây, Hà Nội)"
issue: 391
month: "01"
year: 2010
magazine_pages: "8–9, 12"
pages: "8–9, 12"
lang: vi
permalink: /thtt/391/07-doi-bien-trong-tich-phan-ham-luong-giac/
---

Trong bài viết này, chúng tôi xin được trao đổi một số dạng cơ bản của tích phân hàm lượng giác và các phương pháp đổi biến tương ứng thường gặp trong các kì thi tuyển sinh vào Đại học và Cao đẳng.

Tích phân hàm lượng giác tổng quát có dạng:

$$I = \int_{a}^{b} F(\sin x, \cos x)\, \mathrm{d}x.$$

Tùy thuộc vào tính chất và dạng đặc biệt của hàm $F(\sin x, \cos x)$ hoặc mối quan hệ giữa hàm $F(\sin x, \cos x)$ với các cận lấy tích phân mà chúng ta sử dụng phép đổi biến tương ứng.

### Dạng 1. $F(\sin x, \cos x) = F(-\sin x, -\cos x)$ ($F$ là hàm số chẵn theo $\sin x$ và $\cos x$)

**Cách giải.** Đặt $t = \tan x$ hoặc $t = \cot x$.

#### Thí dụ 1

*Tính tích phân*

$$I = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\sqrt[3]{\sin^3 x - \sin x}}{\sin^3 x}\cot x\, \mathrm{d}x.$$

**Lời giải.** Rõ ràng $F = \dfrac{\sqrt[3]{\sin^3 x - \sin x}}{\sin^3 x}\cot x$ là hàm số chẵn theo $\sin x$ và $\cos x$.

Ta có:

$$I = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\sqrt[3]{1 - \dfrac{1}{\sin^2 x}}}{\sin^2 x}\cot x\, \mathrm{d}x = \int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\sqrt[3]{1 - (1 + \cot^2 x)}}{\sin^2 x}\cot x\, \mathrm{d}x = -\int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\sqrt[3]{\cot^2 x}}{\sin^2 x}\cot x\, \mathrm{d}x.$$

Đặt $t = \cot x \Rightarrow \mathrm{d}t = -\dfrac{1}{\sin^2 x}\mathrm{d}x$.

Khi $x = \dfrac{\pi}{6} \Rightarrow t = \sqrt{3}$; $x = \dfrac{\pi}{3} \Rightarrow t = \dfrac{1}{\sqrt{3}}$.

Từ đó:

$$I = \int_{\sqrt{3}}^{\frac{1}{\sqrt{3}}} t^{\frac{2}{3}} t\, \mathrm{d}t = \int_{\sqrt{3}}^{\frac{1}{\sqrt{3}}} t^{\frac{5}{3}}\mathrm{d}t = \frac{1}{8}\left(\frac{1}{\sqrt[3]{3}} - 9\sqrt[3]{3}\right) \text{ (hoặc đổi dấu theo cận: } \frac{1}{8}\left(9\sqrt[3]{3} - \frac{1}{\sqrt[3]{3}}\right) \text{ nếu xét dấu tích phân ban đầu). } \blacksquare$$

*(Ghi chú: trong bản in THTT, kết quả cuối ghi là $\dfrac{1}{8}\left(9\sqrt[3]{3} - \dfrac{1}{\sqrt[3]{3}}\right)$.)*

### Dạng 2. $F(\sin x, \cos x) = -F(\sin x, -\cos x)$ ($F$ là hàm số lẻ theo $\cos x$)

**Cách giải.** Đặt $t = \sin x$.

#### Thí dụ 2

*Tính tích phân*

$$I = \int_{0}^{\frac{\pi}{2}} \frac{\sin 2x}{(2 + \sin x)^2}\, \mathrm{d}x.$$

**Lời giải.** Ta thấy $F = \dfrac{\sin 2x}{(2 + \sin x)^2} = \dfrac{2\sin x \cos x}{(2 + \sin x)^2}$ là hàm số lẻ theo $\cos x$. Đặt $t = \sin x \Rightarrow \mathrm{d}t = \cos x\, \mathrm{d}x$.

Khi $x = 0 \Rightarrow t = 0$; $x = \dfrac{\pi}{2} \Rightarrow t = 1$.

Từ đó:

$$I = 2\int_{0}^{1} \frac{t}{(2 + t)^2}\, \mathrm{d}t = 2\left(\int_{0}^{1} \frac{\mathrm{d}t}{2 + t} - 2\int_{0}^{1} \frac{\mathrm{d}t}{(2 + t)^2}\right) = 2\left(\ln\frac{3}{2} - \frac{1}{3}\right). \quad \blacksquare$$

### Dạng 3. $F(\sin x, \cos x) = -F(-\sin x, \cos x)$ ($F$ là hàm số lẻ theo $\sin x$)

**Cách giải.** Đặt $t = \cos x$.

#### Thí dụ 3

*Tính tích phân*

$$I = \int_{0}^{\frac{\pi}{6}} \frac{\sin x - \sin^3 x}{\cos 2x}\, \mathrm{d}x.$$

**Lời giải.** Rõ ràng $F = \dfrac{\sin x - \sin^3 x}{\cos 2x}$ là hàm số lẻ theo $\sin x$. Đặt $t = \cos x \Rightarrow \mathrm{d}t = -\sin x\, \mathrm{d}x$.

Khi $x = 0 \Rightarrow t = 1$; $x = \dfrac{\pi}{6} \Rightarrow t = \dfrac{\sqrt{3}}{2}$. Từ đó:

$$I = \int_{0}^{\frac{\pi}{6}} \frac{\sin x - \sin^3 x}{\cos 2x}\, \mathrm{d}x = \int_{0}^{\frac{\pi}{6}} \frac{\sin^2 x - 1}{2\cos^2 x - 1}(-\sin x)\mathrm{d}x = -\int_{0}^{\frac{\pi}{6}} \frac{\cos^2 x}{2\cos^2 x - 1}(-\sin x)\mathrm{d}x = -\int_{1}^{\frac{\sqrt{3}}{2}} \frac{t^2}{2t^2 - 1}\, \mathrm{d}t$$

$$= -\frac{1}{2}\int_{1}^{\frac{\sqrt{3}}{2}} \frac{2t^2 - 1 + 1}{2t^2 - 1}\, \mathrm{d}t = -\frac{1}{2}\left(\int_{1}^{\frac{\sqrt{3}}{2}} \mathrm{d}t + \int_{1}^{\frac{\sqrt{3}}{2}} \frac{\mathrm{d}t}{2t^2 - 1}\right)$$

$$= -\frac{1}{2}\left(\int_{1}^{\frac{\sqrt{3}}{2}} \mathrm{d}t - \frac{1}{2}\int_{1}^{\frac{\sqrt{3}}{2}} \frac{\sqrt{2}t - 1 - (\sqrt{2}t + 1)}{(\sqrt{2}t - 1)(\sqrt{2}t + 1)}\, \mathrm{d}t\right)$$

$$= -\frac{1}{2}\left(\frac{\sqrt{3}}{2} - 1 - \frac{1}{2}\left(\int_{1}^{\frac{\sqrt{3}}{2}} \frac{\mathrm{d}t}{\sqrt{2}t + 1} - \int_{1}^{\frac{\sqrt{3}}{2}} \frac{\mathrm{d}t}{\sqrt{2}t - 1}\right)\right)$$

$$= \frac{1}{2} - \frac{\sqrt{3}}{4} + \frac{1}{4\sqrt{2}}\left(\ln\left(\frac{\sqrt{6}}{2} + 1\right) - \ln(\sqrt{2} + 1) - \ln\left(\frac{\sqrt{6}}{2} - 1\right) + \ln(\sqrt{2} - 1)\right). \quad \blacksquare$$

### Dạng 4. $F(\sin x, \cos x) = \dfrac{a_1 \sin x + b_1 \cos x + c_1}{a_2 \sin x + b_2 \cos x + c_2}$

**Cách giải.** Đặt $t = \tan\dfrac{x}{2}$.

#### Thí dụ 4

*Tính tích phân*

$$I = \int_{0}^{\frac{\pi}{2}} \frac{\mathrm{d}x}{4\sin x + 3\cos x + 5}.$$

**Lời giải.** Đặt $t = \tan\dfrac{x}{2}$ thì:

$$\begin{cases} \mathrm{d}x = \dfrac{2\mathrm{d}t}{1 + t^2} \\[6pt] \sin x = \dfrac{2t}{1 + t^2}; \quad \cos x = \dfrac{1 - t^2}{1 + t^2}. \end{cases}$$

Khi $x = 0 \Rightarrow t = 0$; $x = \dfrac{\pi}{2} \Rightarrow t = 1$. Từ đó:

$$I = \int_{0}^{1} \frac{1}{\dfrac{8t}{1 + t^2} + 3\dfrac{1 - t^2}{1 + t^2} + 5} \cdot \frac{2\mathrm{d}t}{1 + t^2} = \int_{0}^{1} \frac{\mathrm{d}t}{t^2 + 4t + 4} = \int_{0}^{1} \frac{\mathrm{d}(t + 2)}{(t + 2)^2} = \frac{1}{6}. \quad \blacksquare$$

### Một số bài toán khác

#### Thí dụ 5

*Tính tích phân*

$$I = \int_{0}^{\frac{\pi}{2}} \frac{\cos^n x}{\cos^n x + \sin^n x}\, \mathrm{d}x \quad (n \text{ là số nguyên dương}).$$

**Lời giải.** Đặt $t = \dfrac{\pi}{2} - x \Rightarrow \mathrm{d}x = -\mathrm{d}t$.

Khi $x = 0 \Rightarrow t = \dfrac{\pi}{2}$; $x = \dfrac{\pi}{2} \Rightarrow t = 0$.

Từ đó:

$$I = -\int_{\frac{\pi}{2}}^{0} \frac{\cos^n\left(\dfrac{\pi}{2} - t\right)}{\cos^n\left(\dfrac{\pi}{2} - t\right) + \sin^n\left(\dfrac{\pi}{2} - t\right)}\, \mathrm{d}t = \int_{0}^{\frac{\pi}{2}} \frac{\sin^n t}{\sin^n t + \cos^n t}\, \mathrm{d}t = \int_{0}^{\frac{\pi}{2}} \frac{\sin^n x}{\sin^n x + \cos^n x}\, \mathrm{d}x.$$

Do đó:

$$2I = \int_{0}^{\frac{\pi}{2}} \frac{\cos^n x}{\cos^n x + \sin^n x}\, \mathrm{d}x + \int_{0}^{\frac{\pi}{2}} \frac{\sin^n x}{\sin^n x + \cos^n x}\, \mathrm{d}x = \int_{0}^{\frac{\pi}{2}} \mathrm{d}x = \frac{\pi}{2}.$$

Vậy $I = \dfrac{\pi}{4}$. $\blacksquare$

- **Lời bình.** Do cận lấy tích phân có dạng $a = 0$; $b = \dfrac{\pi}{2}$, nên các hàm $\sin x$ và $\cos x$ có mối liên hệ của các góc phụ nhau. Trong trường hợp này ta thường dùng phép đổi biến $t = \dfrac{\pi}{2} - x$.

#### Thí dụ 6

*Tính tích phân*

$$I = \int_{0}^{3\pi} \sin x \cdot \sin 2x \cdot \sin 3x\, \mathrm{d}x.$$

**Lời giải.** Ta có:

$$I = \int_{0}^{\frac{3\pi}{2}} \sin x \cdot \sin 2x \cdot \sin 3x\, \mathrm{d}x + \int_{\frac{3\pi}{2}}^{3\pi} \sin x \cdot \sin 2x \cdot \sin 3x\, \mathrm{d}x \qquad (1)$$

Xét tích phân $J = \displaystyle\int_{\frac{3\pi}{2}}^{3\pi} \sin x \cdot \sin 2x \cdot \sin 3x\, \mathrm{d}x$.

Đặt $t = 3\pi - x \Rightarrow \mathrm{d}x = -\mathrm{d}t$. Khi $x = \dfrac{3\pi}{2} \Rightarrow t = \dfrac{3\pi}{2}$; $x = 3\pi \Rightarrow t = 0$.

Từ đó:

$$J = -\int_{\frac{3\pi}{2}}^{0} \sin(3\pi - t)\cdot \sin(6\pi - 2t)\cdot \sin(9\pi - 3t)\, \mathrm{d}t = -\int_{0}^{\frac{3\pi}{2}} \sin t \cdot \sin 2t \cdot \sin 3t\, \mathrm{d}t = -\int_{0}^{\frac{3\pi}{2}} \sin x \cdot \sin 2x \cdot \sin 3x\, \mathrm{d}x \qquad (2)$$

Từ $(1)$ và $(2)$ ta được $I = 0$. $\blacksquare$

- **Lời bình.** Có thể sử dụng kết quả sau để suy ra kết quả thí dụ 6: *Cho $f(x)$ là hàm liên tục trên đoạn $[0; 2a]$. Khi đó*

$$\int_{0}^{2a} f(x)\, \mathrm{d}x = \int_{0}^{a} \big(f(x) + f(2a - x)\big)\, \mathrm{d}x.$$

*Hướng dẫn.* $\displaystyle\int_{0}^{2a} f(x)\, \mathrm{d}x = \int_{0}^{a} f(x)\, \mathrm{d}x + \int_{a}^{2a} f(x)\, \mathrm{d}x$. Đổi biến số $t = 2a - x$ trong tích phân thứ hai ở vế phải đẳng thức trên được $\displaystyle\int_{a}^{2a} f(x)\, \mathrm{d}x = \int_{a}^{0} f(2a - t)(-\mathrm{d}t) = \int_{0}^{a} f(2a - x)\, \mathrm{d}x$, từ đó suy ra điều cần chứng minh.

### Bài tập đề nghị

Để kết thúc bài viết, mời các bạn hãy thử tính các tích phân sau:

1. $I = \displaystyle\int_{0}^{\frac{\pi}{4}} \tan^6 x\, \mathrm{d}x$;
2. $I = \displaystyle\int_{0}^{\frac{\pi}{2}} \frac{\sin x + 7\cos x + 6}{4\sin x + 3\cos x + 5}\, \mathrm{d}x$;
3. $I = \displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sqrt[4]{\sin^3 x \cdot \cos^5 x}}$;
4. $I = \displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \frac{\cos^3 x + \cos^5 x}{\sin^2 x + \sin^4 x}\, \mathrm{d}x$;
5. $I = \displaystyle\int_{\frac{\pi}{3}}^{\frac{\pi}{4}} \frac{\sin x}{\sqrt{4 - 2\cos 2x}}\, \mathrm{d}x$;
6. $I = \displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \frac{\mathrm{d}x}{\sin^2 x \cdot \cos^4 x}$.
