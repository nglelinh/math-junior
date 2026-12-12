---
layout: thtt_article
title: "Hướng dẫn giải Đề số 7"
slug: "07-huong-dan-giai-de-so-7"
section: "Thử sức trước kì thi"
author: "Trần Văn Hạnh (GV ĐH Phạm Văn Đồng, Quảng Ngãi)"
issue: 431
month: "05"
year: 2013
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/431/07-huong-dan-giai-de-so-7/
---

**Câu 1.** 1) *(Bạn đọc tự giải).*
2) $y' = 3mx^2 - 6mx + 2m + 1$. Điều kiện để hàm số có cực đại, cực tiểu là $m > 3$ hoặc $m < 0$. Đường thẳng $d$ đi qua hai điểm cực trị có phương trình

$$y = \frac{2}{3}(1 - m)x + \frac{10 - m}{3}$$

và luôn đi qua điểm cố định $A\!\left(-\dfrac{1}{2}; 3\right)$. Gọi $H$ là hình chiếu của $M$ lên $d$ thì $MH \le MA = \dfrac{5}{4}$, do đó $\max MH = \dfrac{5}{4}$ khi $H \equiv A$.

**Câu 2.** Phương trình tương đương với $(2\cos x - 1)(\cos x + 1 - \sqrt{3}\sin x) = 0$.
*Đáp số:* $x = \dfrac{\pi}{3} + \dfrac{k2\pi}{3}$ ($k \in \mathbb{Z}$).

**Câu 3.** Biến đổi phương trình về dạng

$$2^{x^2 - 2x + 3}\log_3(x^2 - 2x + 3) = 2^{2|x-1|+2}\log_3(2|x-1| + 2).$$

Xét $f(t) = 2^t \log_3 t$ trên $[2; +\infty)$ có $f'(t) = 2^t \ln 2 \cdot \log_3 t + 2^t \cdot \dfrac{1}{t \ln 3} > 0$ với mọi $t \ge 2$, nên $f(t)$ đồng biến. Suy ra $x^2 - 2x + 3 = 2|x-1| + 2$. Tập nghiệm là $\{-1; 1; 3\}$.

**Câu 4.**

$$I = \int_1^e \frac{\ln x - 1}{x^2\left(1 - \left(\dfrac{\ln x}{x}\right)^2\right)}\,\mathrm{d}x.$$

Đặt $u = \dfrac{\ln x}{x} \implies \mathrm{d}u = \dfrac{1 - \ln x}{x^2}\,\mathrm{d}x$. Khi đó

$$I = -\int_0^{\frac{1}{e}} \frac{\mathrm{d}u}{1 - u^2} = -\frac{1}{2}\ln\left|\frac{u+1}{u-1}\right|\Bigg|_0^{\frac{1}{e}} = \frac{1}{2}\ln\frac{e-1}{e+1}.$$

*(Lưu ý: với cận trên $\frac{1}{e} < 1$, ta có $-\frac{1}{2}\ln\frac{1+1/e}{1-1/e} = \frac{1}{2}\ln\frac{e-1}{e+1}$.)*

**Câu 5.** *(Bạn đọc tự vẽ hình).* Hạ $DH \perp (ABC)$, $HK \perp AB$, $HM \perp AC \implies DK \perp AB$, $DM \perp AC$ và $\widehat{KAH} = \dfrac{\alpha}{2}$. Ta có $AK = AD\cos\widehat{DAB} = c\cos\alpha$, $AH = \dfrac{AK}{\cos\widehat{KAH}} = \dfrac{c\cos\alpha}{\cos\frac{\alpha}{2}}$, suy ra

$$DH = \sqrt{AD^2 - AH^2} = \frac{c}{\sin\alpha}(1 - \cos\alpha)\sqrt{1 + 2\cos\alpha}.$$

Vậy $V = \dfrac{1}{3}DH \cdot S_{ABC} = \dfrac{1}{6}abc(1 - \cos\alpha)\sqrt{1 + 2\cos\alpha}$.

**Câu 6.** Dùng bất đẳng thức Cauchy–Schwarz dạng $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} \ge \dfrac{(a+b+c)^2}{x+y+z}$ và Bunyakovsky:

$$\frac{x^2+1}{y} + \frac{y^2+1}{z} + \frac{z^2+1}{x} \ge \frac{\bigl(\sqrt{x^2+1} + \sqrt{y^2+1} + \sqrt{z^2+1}\bigr)^2}{x+y+z}$$

$$= \frac{6 + 2\bigl(\sqrt{(x^2+1)(y^2+1)} + \sqrt{(y^2+1)(z^2+1)} + \sqrt{(z^2+1)(x^2+1)}\bigr)}{x+y+z} \ge \frac{6 + 4(x+y+z)}{x+y+z} = 4 + \frac{6}{x+y+z}.$$

Suy ra

$$P \ge 4 + \frac{5}{x+y+z} \ge 4 + \frac{5}{\sqrt{3(x^2+y^2+z^2)}} = 4 + \frac{5}{3} = \frac{17}{3}.$$

Vậy $\min P = \dfrac{17}{3}$ khi $x = y = z = 1$.

**Câu 7a.** 1) Gọi $A(a; 2a-2) \in d_1$, $B(b; -b-3) \in d_2$. Xét hai trường hợp $P$ nằm ngoài đoạn $AB$ ($\overrightarrow{PA} = 2\overrightarrow{PB}$) và $P$ nằm trong đoạn $AB$ ($\overrightarrow{PA} = -2\overrightarrow{PB}$), tìm được hai đường thẳng $\Delta_1: 5x - 4y - 15 = 0$ và $\Delta_2: 7x - 2y - 21 = 0$.

**Câu 8a.** Đoạn $AB$ ngắn nhất khi và chỉ khi $AB$ là đoạn vuông góc chung của $(d_1)$ và $(d_2)$.
*Đáp số:* $A(5; -5; 2)$, $B\!\left(\dfrac{17}{3}; -\dfrac{13}{3}; \dfrac{8}{3}\right)$.

**Câu 9a.** Gọi $x = \overline{a_1a_2a_3a_4a_5a_6}$ ($a_1 \ne 0$).
- Số phần tử không gian mẫu: $9 \cdot A_9^5 = 136080$.
- Biến cố $A$: "Số tự nhiên có 6 chữ số đôi một khác nhau và chứa $0, 1, 2$". Số kết quả thuận lợi là $5 \cdot 5 \cdot 4 \cdot A_7^3 = 21000$ (chữ số $0$ có $5$ vị trí, chữ số $1$ có $5$ vị trí, chữ số $2$ có $4$ vị trí, $3$ chữ số còn lại có $A_7^3$ cách).

Vậy $P(A) = \dfrac{21000}{136080} = \dfrac{25}{162}$.

**Câu 7b.** Vì $M(x_0; y_0) \in (E)$ nên $\dfrac{x_0^2}{a^2} + \dfrac{y_0^2}{b^2} = 1$. Với hai tiêu điểm $F_1(-c; 0)$, $F_2(c; 0)$ ta có

$$d(F_1, \Delta)\cdot d(F_2, \Delta) = \frac{\left|\dfrac{cx_0^2}{a^4} - 1\right|}{\dfrac{x_0^2}{a^4} + \dfrac{y_0^2}{b^4}} = b^2.$$

**Câu 8b.** Qua $A$ dựng $d' \parallel d$, chọn $M \in d'$ ($M \ne A$) và gọi $H, K$ lần lượt là hình chiếu của $M$ trên $\Delta$ và $(\alpha)$. Ta có $\widehat{(d, \Delta)} = \widehat{MAH} \implies \sin\widehat{(d, \Delta)} = \dfrac{MH}{AM}$. Góc này nhỏ nhất khi $H \equiv K$, tức $\Delta$ là đường thẳng $AK$. Tìm được $K\!\left(\dfrac{2}{3}; \dfrac{5}{3}; -\dfrac{4}{3}\right)$, phương trình $\Delta: \dfrac{x-1}{-1} = \dfrac{y-1}{2} = \dfrac{z+1}{-1}$.

**Câu 9b.** Xét $f(x) = 3x - x^3$ trên $\left(0; \dfrac{\pi}{2}\right)$. Lập bảng biến thiên suy ra $0 < f(x) \le 2$, do đó $\dfrac{2}{3x - x^3} \ge 1$ và $\sin 2x < 1$ với mọi $x \in \left(0; \dfrac{\pi}{2}\right)$. Vậy $\sin 2x < 1 \le \dfrac{2}{3x - x^3}$ với mọi $x \in \left(0; \dfrac{\pi}{2}\right)$.
